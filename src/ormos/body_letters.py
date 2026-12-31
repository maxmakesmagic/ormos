"""Index four- and five-letter substrings of article and transcript text."""

import sqlite3
import struct
import subprocess
from collections.abc import Iterator
from pathlib import Path
from tempfile import TemporaryFile
from typing import BinaryIO

# The local helper writes pairs of native uint32s followed by the encoded IDs.
_HEADER = struct.Struct("=II")


def _postings(data: BinaryIO) -> Iterator[tuple[int, bytes]]:
    """Read one posting list per key, in key order for deterministic packs."""
    data.seek(0)
    while header := data.read(_HEADER.size):
        key, size = _HEADER.unpack(header)
        ids = data.read(size)
        if len(ids) != size:
            raise ValueError("Incomplete body index posting list")
        yield key, ids


def build_letters(
    db: sqlite3.Connection, source: sqlite3.Connection, scratch: Path
) -> None:
    """Compile the helper in the build directory and stream the source rows once."""
    helper = scratch / "body_letters"
    subprocess.run(
        ["c++", "-std=c++17", "-O3", Path(__file__).with_suffix(".cpp"), "-o", helper],
        check=True,
    )
    with TemporaryFile(dir=scratch) as output:
        with subprocess.Popen(
            [helper], stdin=subprocess.PIPE, stdout=output
        ) as process:
            assert process.stdin is not None
            with process.stdin as stream:
                for key, body in source.execute(
                    "SELECT rowid, body FROM words ORDER BY rowid"
                ):
                    # RE2 also matches long s and the Kelvin sign for ASCII /i.
                    # The final regex checks the original text, including its case.
                    text = body.replace("\n", " ").replace("ſ", "s").replace("K", "K")
                    stream.write(f"{key} {text}\n".encode())
            if process.wait():
                raise subprocess.CalledProcessError(process.returncode, [helper])
        db.execute("CREATE TABLE postings(id INTEGER PRIMARY KEY, docs BLOB NOT NULL)")
        db.executemany("INSERT INTO postings VALUES(?,?)", _postings(output))
