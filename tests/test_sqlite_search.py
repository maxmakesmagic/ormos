"""Exercise SQLite search against the same documents as the static archive."""

import sqlite3
import struct
from contextlib import closing
from dataclasses import replace
from itertools import pairwise
from pathlib import Path

import pytest
import zstandard
from msgspec import msgpack

from ormos.body_letters import build_letters
from ormos.content import Document, Person
from ormos.media_search import MediaSearchRecord
from ormos.paths import site_file, write_new
from ormos.sqlite_search import PACKS, SQLiteSearchIndex


def _unpack(path: Path) -> sqlite3.Connection:
    """Read exactly the offsets and frames used by the range reader."""
    data = path.read_bytes()
    header = struct.Struct("<8sIQQ")
    magic, block, size, count = header.unpack_from(data)
    assert magic == b"ORMOSFT1" and block == 128 * 1024
    offsets = struct.unpack_from(f"<{count + 1}Q", data, header.size)
    assert offsets[0] == header.size + 8 * (count + 1)
    assert offsets[-1] == len(data)
    codec = zstandard.ZstdDecompressor()
    pieces = [codec.decompress(data[start:end]) for start, end in pairwise(offsets)]
    dbfile = path.with_suffix(".db")
    assert dbfile.write_bytes(b"".join(pieces)) == size
    return sqlite3.connect(dbfile)


def _letter_key(word: str) -> int:
    """Encode letters first and append a lowercase bit for each position."""
    letters = "".join(f"{ord(c.lower()) - 96:05b}" for c in word)
    case = "".join("1" if c.islower() else "0" for c in word)
    return int(letters + case, 2)


def test_snapshot(tmp_path: Path) -> None:
    """Keep text, name order and transcript metadata aligned with the side indexes."""
    site = tmp_path / "site"
    records = tmp_path / "search.msgpack"
    output = tmp_path / "packs"
    article = Document(
        id="a",
        path="/en/article",
        kind="article",
        lang="en",
        published="2002-09-23",
        title="Tribal",
        column="Original",
        column_slug="makingmagic",
        authors=(Person("writer", "Writer"), Person("editor", "Editor")),
    )
    deck = replace(
        article,
        id="deck",
        path="/de/deck",
        kind="deck",
        lang="de",
        title="ÄÖ",
        authors=(),
    )
    skipped = replace(
        article, id="skip", path="/absent", search_exclusion="Repeated text"
    )
    write_new(site_file(site, deck.path), "<main>deck</main>")
    write_new(
        site_file(site, article.path),
        "<nav>navigation</nav><main data-pagefind-body>Black<i>Lotus</i>"
        "<span data-pagefind-ignore>widget</span><script>script</script> UB</main>",
    )
    write_new(site_file(site, "/columns/makingmagic"), "<h1>Making Magic</h1>")
    recording = MediaSearchRecord(
        "/videos/one",
        "Pro Tour",
        "video",
        "ja",
        "決勝戦 " + "試合" * 55000,
        event="Kobe",
    )
    records.write_bytes(msgpack.encode(([article, skipped, deck], (recording,))))
    SQLiteSearchIndex(site, output, workers=2).build(records)
    assert {p.name for p in output.iterdir()} == set(PACKS)
    with closing(_unpack(output / "current-sqlite.pack")) as db:
        assert db.execute(
            "SELECT id,url,in_titles FROM pages ORDER BY id"
        ).fetchall() == [
            (1, "/de/deck", 0),
            (2, "/en/article", 1),
            (3, "/videos/one", 0),
        ]
        assert db.execute("SELECT name FROM columns").fetchone() == ("Making Magic",)
        assert db.execute(
            "SELECT name FROM page_authors JOIN authors USING(slug) ORDER BY position"
        ).fetchall() == [("Writer",), ("Editor",)]
        assert db.execute("SELECT body FROM words WHERE rowid=2").fetchone() == (
            "Black Lotus UB",
        )
        assert db.execute(
            "SELECT rowid FROM words WHERE words MATCH 'lotus'"
        ).fetchall() == [(2,)]
        assert db.execute("SELECT body FROM words WHERE rowid=3").fetchone() == (
            recording.content,
        )
        assert db.execute("SELECT * FROM video_events").fetchone() == (3, "Kobe")
    for name, term, key in (
        ("body-none", "lot", 2),
        ("body-none", "決勝戦", 3),
        ("title-none", "rib", 2),
        ("body-short", "ub", 2),
    ):
        with closing(_unpack(output / (name + ".pack"))) as db:
            assert db.execute(
                "SELECT rowid FROM grams WHERE grams MATCH ?", (term,)
            ).fetchall() == [(key,)]
        (output / (name + ".db")).unlink()
    with closing(_unpack(output / "title-length.pack")) as db:
        assert db.execute("SELECT id FROM lengths WHERE n=2").fetchall() == [(1,)]
    with closing(_unpack(output / "body-letters.pack")) as db:
        expected = {_letter_key("deck"): b"\x01"}
        for term in ("Blac", "lack", "Black", "Lotu", "otus", "Lotus"):
            expected[_letter_key(term)] = b"\x02"
        assert dict(db.execute("SELECT id,docs FROM postings")) == expected


def test_letter_postings(tmp_path: Path) -> None:
    """Keep case, boundaries and increasing IDs across the native helper."""
    with (
        closing(sqlite3.connect(":memory:")) as source,
        closing(sqlite3.connect(":memory:")) as db,
    ):
        source.execute("CREATE TABLE words(body TEXT)")
        source.executemany(
            "INSERT INTO words(rowid,body) VALUES(?,?)",
            (
                (1, "Abcde Abcde abcde16 AB\nCD Karn ſeas"),
                (2, ""),
                (129, "Abcde"),
                (16513, "Abcde"),
            ),
        )
        build_letters(db, source, tmp_path)
        rows = dict(db.execute("SELECT id,docs FROM postings"))
        for term in ("Abcd", "Abcde", "bcde"):
            assert rows[_letter_key(term)] == b"\x01\x80\x01\x80\x80\x01"
        for term in ("abcd", "abcde", "Karn", "seas"):
            assert rows[_letter_key(term)] == b"\x01"
        assert len(rows) == 7


def test_missing_page_and_public_output(tmp_path: Path) -> None:
    """Fail the build instead of quietly uploading a partial or public index."""
    records = tmp_path / "records"
    doc = Document("a", "article", "en", "/missing", "Missing", "", "", "", ())
    records.write_bytes(msgpack.encode(([doc], ())))
    site = tmp_path / "site"
    with pytest.raises(ValueError, match="outside"):
        SQLiteSearchIndex(site, site / "packs", workers=1).build(records)
    with pytest.raises(FileNotFoundError):
        SQLiteSearchIndex(site, tmp_path / "packs", workers=1).build(records)
