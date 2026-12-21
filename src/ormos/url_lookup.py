"""Index archived source URLs by hash for the lookup page."""

import csv
import json
import logging
from collections import defaultdict
from collections.abc import Iterator
from hashlib import sha1
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .content import Document
from .paths import read_json_lines, write_new
from .site import Site

URL_LOOKUP_ROUTE = "/lookup"
URL_LOOKUP_SCRIPT = "url-lookup.js"
_ARCHIVE_HOSTS = ("ormos.uk", "archive.ormos.uk")
logger = logging.getLogger(__name__)


def _url_rows(source: Path) -> Iterator[tuple[str, str]]:
    if source.suffix == ".csv":
        with source.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                yield row["old_url"], row["new_url"]
    else:
        for row in read_json_lines(source):
            yield row["old_url"], row["new_url"]


def _target_path(target: str) -> str | None:
    parts = urlsplit(target)
    if parts.netloc:
        host = parts.netloc.lower()
        if parts.scheme not in ("http", "https") or host not in _ARCHIVE_HOSTS:
            return None
    elif parts.scheme or not parts.path.startswith("/"):
        return None
    return unquote(parts.path).rstrip("/") or "/"


def _hash_url(url: str) -> str:
    # Match DeeKay's URL hash format. The digest is a lookup key.
    return sha1(url.encode("utf-8"), usedforsecurity=False).hexdigest()


def _preference(document: Document) -> tuple[bool, str, str]:
    return document.lang.split("-", 1)[0].lower() != "en", document.lang, document.id


def _add(site: Site, urls: dict[str, str], key: str, document_id: str) -> None:
    previous = urls.setdefault(key, document_id)
    if previous != document_id:
        urls[key] = min(
            (site.entries[previous], site.entries[document_id]), key=_preference
        ).id


def write_url_lookup(
    site: Site, source: Path | None, *, page_urls: dict[str, str] | None = None
) -> None:
    """Write hash buckets that lead to permanent IDs for published documents."""
    ids_by_path = {record.path: record.id for record in site.entries.values()}
    buckets: defaultdict[str, dict[str, str]] = defaultdict(dict)
    if source is not None:
        for url, target in _url_rows(source):
            path = _target_path(target)
            if path is None:
                continue
            alias = site.redirects.get(path)
            document_id = ids_by_path.get(alias.target if alias else path)
            if document_id is not None:
                key = _hash_url(url)
                _add(site, buckets[key[:2]], key[2:], document_id)

    # The exported map already resolves language and duplicate captures.
    captured: dict[str, str] = {}
    for record in site.entries.values():
        for url in record.source_urls:
            if url.lower().startswith(("http://", "https://")):
                key = _hash_url(url)
                if key[2:] not in buckets.get(key[:2], {}):
                    _add(site, captured, key, record.id)
    for key, document_id in captured.items():
        buckets[key[:2]][key[2:]] = document_id

    # Keep permanent links for story pages. Standalone hubs have no article IDs.
    hubs: defaultdict[str, dict[str, str]] = defaultdict(dict)
    for url, path in (page_urls or {}).items():
        digest = _hash_url(url)
        if path in ids_by_path:
            path = f"/id/{ids_by_path[path]}"
        hubs[digest[:2]][digest[2:]] = path

    # The public host serves /assets/ directly and rewrites page paths to HTML.
    directory = site.output / "assets" / "url-lookup"
    for code in range(256):
        prefix = f"{code:02x}"
        bucket = buckets.get(prefix, {})
        values = {key: f"/id/{document_id}" for key, document_id in bucket.items()}
        values = hubs.get(prefix, {}) | values
        contents = json.dumps(values, sort_keys=True, separators=(",", ":"))
        write_new(directory / f"{prefix}.json", contents + "\n")
    count = sum(map(len, buckets.values()))
    logger.info("Indexed %s source URLs for permalink lookup", f"{count:,}")
