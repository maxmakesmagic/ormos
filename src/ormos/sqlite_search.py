"""Build compressed, range-readable SQLite files from the rendered archive."""

from __future__ import annotations

import argparse
import logging
import os
import re
import sqlite3
import struct
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager
from dataclasses import dataclass
from enum import Enum
from multiprocessing import Pool
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

import zstandard
from lxml import html
from msgspec import msgpack

from .body_letters import build_letters
from .content import Document
from .media_search import MediaSearchRecord
from .paths import site_file

logger = logging.getLogger(__name__)

# The Function can fetch the directory and read any block independently.
BLOCK_SIZE = 128 * 1024
HEADER = struct.Struct("<8sIQQ")
SHORT_WORD = re.compile(rb"\b[a-z]{1,2}\b")
CONTENT_PACK = "current-sqlite.pack"


def pack(source: Path, target: Path) -> None:
    """Write a header, absolute block offsets and individual Zstandard frames."""
    size = source.stat().st_size
    count = (size + BLOCK_SIZE - 1) // BLOCK_SIZE
    compressor = zstandard.ZstdCompressor(level=6, write_checksum=True)
    offsets = []
    with source.open("rb") as db, target.open("xb") as out:
        out.write(HEADER.pack(b"ORMOSFT1", BLOCK_SIZE, size, count))
        out.seek((count + 1) * 8, 1)
        while block := db.read(BLOCK_SIZE):
            offsets.append(out.tell())
            out.write(compressor.compress(block))
        offsets.append(out.tell())
        out.seek(HEADER.size)
        out.write(struct.pack(f"<{count + 1}Q", *offsets))
    logger.info("Packed %s (%s bytes)", target.name, f"{target.stat().st_size:,}")


def page_text(path: Path) -> str:
    """Extract the searchable text from the rendered page."""
    page = html.fromstring(path.read_text(encoding="utf-8"))
    for node in page.xpath(
        "//*[@data-pagefind-ignore]|//style|//script|//template|//noscript"
    ):
        node.drop_tree()
    regions = page.xpath("//*[@data-pagefind-body]") or page.xpath("//main")
    if not regions:
        raise ValueError(f"Missing search body in {path}")
    return " ".join(
        " ".join(part for region in regions for part in region.itertext()).split()
    )


def _column_names(site: Path) -> dict[str, str]:
    labels = {}
    for path in (site / "columns").glob("*/index.html"):
        page = html.fromstring(path.read_text(encoding="utf-8"))
        if title := page.xpath("string(//h1[1])").strip():
            labels[path.parent.name] = title
    return labels


@contextmanager
def _database(path: Path) -> Iterator[sqlite3.Connection]:
    """Prepare and check each disposable database before compression."""
    with closing(sqlite3.connect(path)) as db:
        # A failed build discards the entire scratch directory.
        db.executescript("""
            PRAGMA journal_mode=OFF;
            PRAGMA synchronous=OFF;
            PRAGMA cache_size=-131072;
            PRAGMA foreign_keys=ON;
        """)
        yield db
        db.executescript("VACUUM;")
        if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
            raise ValueError(f"SQLite integrity check failed for {path.name}")


class _ContentWriter:
    """Write documents, bylines and transcripts into the same SQLite database."""

    def __init__(self, db: sqlite3.Connection, site: Path) -> None:
        self.db = db
        self.columns = _column_names(site)
        self.authors: dict[str, str] = {}
        db.executescript("""
            CREATE TABLE authors(slug TEXT PRIMARY KEY,name TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE columns(slug TEXT PRIMARY KEY,name TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE pages(id INTEGER PRIMARY KEY,url TEXT UNIQUE NOT NULL,title TEXT NOT NULL,
            lang TEXT NOT NULL,kind TEXT NOT NULL,published TEXT NOT NULL,
            category TEXT REFERENCES columns(slug),in_titles INTEGER NOT NULL);
            CREATE TABLE video_events(page_id INTEGER PRIMARY KEY REFERENCES pages(id),name TEXT NOT NULL);
            CREATE TABLE page_authors(page_id INTEGER REFERENCES pages(id),position INTEGER NOT NULL,
            slug TEXT REFERENCES authors(slug),PRIMARY KEY(page_id,position)) WITHOUT ROWID;
            CREATE INDEX by_author ON page_authors(slug,page_id);
            CREATE VIRTUAL TABLE words USING fts5(title,body,tokenize='unicode61 remove_diacritics 2');
        """)

    def page(self, key: int, page: Document, text: str) -> None:
        """Keep the site's column label and author credit order."""
        slug = page.column_slug
        if slug:
            self.db.execute(
                "INSERT OR IGNORE INTO columns VALUES(?,?)",
                (slug, self.columns.get(slug, slug)),
            )
        self.db.execute(
            "INSERT INTO pages VALUES(?,?,?,?,?,?,?,?)",
            (
                key,
                page.path,
                page.title,
                page.lang,
                page.kind,
                page.published,
                slug or None,
                page.in_title_search,
            ),
        )
        for pos, person in enumerate(page.authors, 1):
            if person.slug not in self.authors:
                self.db.execute(
                    "INSERT INTO authors VALUES(?,?)", (person.slug, person.name)
                )
                self.authors[person.slug] = person.name
            elif self.authors[person.slug] != person.name:
                raise ValueError(f"Conflicting names for author {person.slug}")
            self.db.execute(
                "INSERT INTO page_authors VALUES(?,?,?)", (key, pos, person.slug)
            )
        self.db.execute(
            "INSERT INTO words(rowid,title,body) VALUES(?,?,?)",
            (key, page.title, text),
        )

    def transcript(self, key: int, record: MediaSearchRecord) -> None:
        """Keep transcript text out of the article title search."""
        self.db.execute(
            "INSERT INTO pages VALUES(?,?,?,?,?,?,NULL,0)",
            (
                key,
                record.url,
                record.title,
                record.language,
                record.kind,
                record.published,
            ),
        )
        if record.event:
            self.db.execute("INSERT INTO video_events VALUES(?,?)", (key, record.event))
        self.db.execute(
            "INSERT INTO words(rowid,title,body) VALUES(?,?,?)",
            (key, record.title, record.content),
        )

    def finish(self) -> None:
        """Create the indexes once every row is present."""
        self.db.executescript("""
            INSERT INTO words(words) VALUES ('optimize');
            CREATE INDEX bydate ON pages(lang,published,id);
            CREATE INDEX bycolumn ON pages(lang,category,id);
            CREATE INDEX bytitle ON pages(lang,title COLLATE NOCASE,id);
        """)


class _LookupIndex(Enum):
    """Each lookup stores candidate row IDs from the main search database."""

    BODY_TRIGRAMS = "body-none"
    BODY_LETTERS = "body-letters"
    TITLE_TRIGRAMS = "title-none"
    SHORT_WORDS = "body-short"
    TITLE_LENGTHS = "title-length"

    @property
    def filename(self) -> str:
        return f"{self.value}.pack"

    def build(self, content: Path, output: Path) -> None:
        """Read the completed database through a separate read-only connection."""
        path = content.with_name(f"{self.value}.db")
        uri = content.resolve().as_uri() + "?mode=ro"
        with closing(sqlite3.connect(uri, uri=True)) as source, _database(path) as db:
            if self is _LookupIndex.BODY_LETTERS:
                build_letters(db, source, content.parent)
            elif self is _LookupIndex.TITLE_LENGTHS:
                db.execute(
                    "CREATE TABLE lengths(n INTEGER,id INTEGER,PRIMARY KEY(n,id)) WITHOUT ROWID"
                )
                db.executemany(
                    "INSERT INTO lengths VALUES(?,?)",
                    source.execute("SELECT length(title),id FROM pages"),
                )
            else:
                self._text_index(db, source)
        pack(path, output / self.filename)

    def _text_index(self, db: sqlite3.Connection, source: sqlite3.Connection) -> None:
        tokenizer = (
            "ascii" if self is _LookupIndex.SHORT_WORDS else "trigram case_sensitive 1"
        )
        db.execute(f"""CREATE VIRTUAL TABLE grams USING fts5(
                value,tokenize='{tokenizer}',content='',detail=none,columnsize=0)""")
        db.executemany(
            "INSERT INTO grams(rowid,value) VALUES(?,?)", self._terms(source)
        )
        db.execute("INSERT INTO grams(grams) VALUES('optimize')")
        db.execute("INSERT INTO grams(grams) VALUES('integrity-check')")

    def _terms(self, source: sqlite3.Connection) -> Iterator[tuple[int, str]]:
        if self is _LookupIndex.TITLE_TRIGRAMS:
            rows = source.execute("SELECT id,title FROM pages NOT INDEXED")
        else:
            rows = source.execute("SELECT rowid,body FROM words")
        for key, text in rows:
            if self is _LookupIndex.SHORT_WORDS:
                # RE2 uses ASCII word boundaries, even for UTF-8 text.
                words = sorted(set(SHORT_WORD.findall(text.encode().lower())))
                if words:
                    yield key, b" ".join(words).decode("ascii")
            else:
                yield key, text.casefold()


PACKS = (CONTENT_PACK, *(index.filename for index in _LookupIndex))


@dataclass(frozen=True, slots=True)
class SQLiteSearchIndex:
    """Build the archive database and its lookup indexes as one snapshot."""

    site: Path
    output: Path
    workers: int

    def build(self, records: Path) -> None:
        """Generate every index from the same row IDs, outside the public site."""
        if self.output.resolve().is_relative_to(self.site.resolve()):
            raise ValueError("Search indexes must be outside the public site")
        self.output.mkdir(parents=True, exist_ok=False)
        start = perf_counter()
        with TemporaryDirectory(dir=self.output.parent) as scratch:
            content = Path(scratch) / "search.db"
            self._build_content(content, records)
            with ThreadPoolExecutor(max_workers=self.workers) as pool:
                jobs = [
                    pool.submit(index.build, content, self.output)
                    for index in _LookupIndex
                ]
                pack(content, self.output / CONTENT_PACK)
                for job in jobs:
                    job.result()
        logger.info("Built the SQLite snapshot in %.1fs", perf_counter() - start)

    def _build_content(self, content: Path, records: Path) -> None:
        documents, media = msgpack.decode(
            records.read_bytes(),
            type=tuple[list[Document], tuple[MediaSearchRecord, ...]],
        )
        pages = sorted(
            (d for d in documents if not d.search_exclusion), key=lambda d: d.path
        )
        if not pages:
            raise ValueError("No searchable pages")
        paths = (site_file(self.site, page.path) for page in pages)
        with _database(content) as db:
            writer = _ContentWriter(db, self.site)
            with Pool(self.workers) as pool:
                bodies = pool.imap(page_text, paths, chunksize=64)
                for key, (page, text) in enumerate(zip(pages, bodies, strict=True), 1):
                    writer.page(key, page, text)
                    if key % 25000 == 0:
                        logger.info("Indexed %s pages", f"{key:,}")
            for key, record in enumerate(media, len(pages) + 1):
                writer.transcript(key, record)
            writer.finish()
        logger.info(
            "Indexed %s pages and %s transcripts", f"{len(pages):,}", f"{len(media):,}"
        )


def main() -> None:
    """Prepare a snapshot from an archive build with --search-input."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("records", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    index = SQLiteSearchIndex(args.site, args.output, min(4, os.cpu_count() or 1))
    index.build(args.records)


if __name__ == "__main__":
    main()
