"""Look up Wizards downloads using only HTTP response headers."""

from __future__ import annotations

import logging
import os
import re
import sqlite3
import time
from collections.abc import Iterator
from contextlib import ExitStack, closing, contextmanager
from dataclasses import dataclass, field
from http.client import HTTPSConnection
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit

from .media_inventory import MediaIndex
from .media_links import wizards_source

logger = logging.getLogger(__name__)
_TTL = 24 * 60 * 60
# Akamai NetStorage can append a timestamp in whole or fractional seconds.
_WIZARDS_TAG = re.compile(r'"([a-fA-F0-9]{32})(?::[0-9]+(?:\.[0-9]+)?)?"')


@dataclass(frozen=True)
class Headers:
    """Store only fields needed for matching and inspecting a response."""

    status: int
    length: str = ""
    etag: str = ""
    modified: str = ""
    checked: int = field(default_factory=lambda: int(time.time()))

    def match(self, index: MediaIndex) -> tuple[str, list[str]]:
        """Return all candidates or an explicit reason for an empty result."""
        if self.status in {404, 410}:
            return "unavailable", []
        if self.status == 429 or self.status >= 500:
            return "error", []
        tag = _WIZARDS_TAG.fullmatch(self.etag)
        if (
            self.status != 200
            or not tag
            or not re.fullmatch("[0-9]{1,19}", self.length)
        ):
            return "inconclusive", []
        size = int(self.length)
        if not size:
            return "inconclusive", []
        if urls := index.matches.get((size, tag[1].lower())):
            return "match", urls
        if size in index.multipart_sizes:
            return "inconclusive", []
        return "no_match", []


def source_url(url: str) -> str:
    """Use HTTPS for the original Wizards URL, including for dated Wayback links."""
    source = wizards_source(url)
    if source is None:
        raise ValueError("Expected a Wizards URL or a Wayback link to one")
    _, parts = source
    host = parts.hostname or ""
    if not re.fullmatch("[a-z0-9.-]+", host):
        raise ValueError("Invalid Wizards host")
    path = quote(parts.path or "/", safe="/%:@!$&'()*+,;=-._~")
    query = quote(parts.query, safe="/%:@!$&'()*+,;=-._~?")
    return parts._replace(scheme="https", netloc=host, path=path, query=query).geturl()


def _head(url: str) -> Headers:
    # A generic redirect handler can turn HEAD into GET. Follow only Wizards
    # redirects, and issue HEAD explicitly on every hop.
    for _ in range(6):
        parts = urlsplit(url)
        target = parts.path + ("?" + parts.query if parts.query else "")
        with closing(HTTPSConnection(parts.netloc, timeout=20)) as conn:
            conn.request("HEAD", target, headers={"User-Agent": "Ormos media lookup"})
            with conn.getresponse() as response:
                if response.status in {301, 302, 303, 307, 308}:
                    location = response.getheader("Location")
                    if not location:
                        return Headers(response.status)
                    url = source_url(urljoin(url, location))
                    continue
                return Headers(
                    response.status,
                    response.getheader("Content-Length") or "",
                    response.getheader("ETag") or "",
                    response.getheader("Last-Modified") or "",
                )
    raise ValueError("Too many redirects")


@contextmanager
def header_cache() -> Iterator[sqlite3.Connection | None]:
    """Open the optional user cache. Commit each lookup so batches can resume."""
    with ExitStack() as stack:
        try:
            root = os.environ.get("XDG_CACHE_HOME")
            base = (
                Path(root)
                if root and Path(root).is_absolute()
                else Path.home() / ".cache"
            )
            folder = base / "ormos"
            folder.mkdir(mode=0o700, parents=True, exist_ok=True)
            db = sqlite3.connect(folder / "media-index.sqlite3", isolation_level=None)
            stack.callback(db.close)
            db.execute(
                "CREATE TABLE IF NOT EXISTS heads (url TEXT PRIMARY KEY, "
                "checked INTEGER, length TEXT, etag TEXT, modified TEXT)"
            )
            db.execute(
                "DELETE FROM heads WHERE checked <= ?", (int(time.time()) - _TTL,)
            )
        except (OSError, sqlite3.Error, RuntimeError) as exc:
            logger.warning("Running without a local cache: %s", exc)
            db = None
        yield db


def lookup(url: str, db: sqlite3.Connection | None, *, refresh: bool) -> Headers:
    """Read a recent successful response or fetch headers for one original URL."""
    if db is not None:
        try:
            if refresh:
                db.execute("DELETE FROM heads WHERE url = ?", (url,))
            else:
                now = int(time.time())
                row = db.execute(
                    "SELECT length, etag, modified, checked FROM heads "
                    "WHERE url = ? AND checked > ? AND checked <= ?",
                    (url, now - _TTL, now),
                ).fetchone()
                if row and all(isinstance(value, str) for value in row[:3]):
                    return Headers(200, *row)
        except sqlite3.Error as exc:
            logger.warning("Could not read cached headers: %s", exc)
            db = None
    result = _head(url)
    if result.status == 200 and db is not None:
        try:
            db.execute(
                "INSERT OR REPLACE INTO heads VALUES (?, ?, ?, ?, ?)",
                (url, result.checked, result.length, result.etag, result.modified),
            )
        except sqlite3.Error as exc:
            logger.warning("Could not cache response headers: %s", exc)
    return result
