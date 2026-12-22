"""Find media files missing from the URL map or from links in a built archive."""

import argparse
import csv
import json
import logging
import os
import sys
from collections import defaultdict
from collections.abc import Iterator
from html.parser import HTMLParser
from mimetypes import guess_type
from pathlib import Path
from typing import TextIO
from urllib.parse import quote, unquote, urlsplit

from .html import MEDIA_ORIGIN
from .paths import read_json_lines
from .r2_list import R2ListingError, R2ObjectListing

_HOST = urlsplit(MEDIA_ORIGIN).netloc
logger = logging.getLogger(__name__)


def _media_key(url: str) -> str | None:
    try:
        parts = urlsplit(url.strip())
        if parts.scheme not in ("", "https", "http") or parts.hostname != _HOST:
            return None
        if parts.port not in (None, 80 if parts.scheme == "http" else 443):
            return None
    except ValueError:
        return None
    return unquote(parts.path.removeprefix("/")) or None


class _MediaLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.keys: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Include player sources as well as links to downloads."""
        for name, value in attrs:
            is_link = name in {"href", "src", "data-flash-player"} or (
                tag == "object" and name == "data"
            )
            if is_link and value and (key := _media_key(value)):
                self.keys.add(key)


def _raise_walk_error(error: OSError) -> None:
    raise error


def _linked_keys(site: Path) -> set[str]:
    host = _HOST.encode()
    parser = _MediaLinks()
    pages = 0
    for directory, _, names in os.walk(site, onerror=_raise_walk_error):
        for name in names:
            if not name.lower().endswith((".html", ".htm")):
                continue
            pages += 1
            html = (Path(directory) / name).read_bytes()
            if host in html.lower():
                parser.reset()
                parser.feed(html.decode("utf-8"))
                parser.close()
            if pages % 100_000 == 0:
                logger.info("Scanned %s HTML files so far", f"{pages:,}")
    logger.info("Scanned %s HTML files", f"{pages:,}")
    return parser.keys


def _objects(inventory: Path | None) -> Iterator[tuple[str, int, str]]:
    if inventory is None:
        account = os.environ.get("ORMOS_R2_ACCOUNT_ID")
        token = os.environ.get("ORMOS_R2_LIST_TOKEN")
        if not account or not token:
            raise ValueError(
                "Set ORMOS_R2_ACCOUNT_ID and ORMOS_R2_LIST_TOKEN or use --inventory"
            )
        for path, meta in R2ObjectListing(account, "ormosmedia", token).objects():
            yield path, meta["ContentLength"], meta.get("ContentType", "")
        return

    rows = json.loads(inventory.read_bytes())
    if not isinstance(rows, list):
        raise TypeError(f"Expected an rclone lsjson inventory at {inventory}")
    for row in rows:
        if not isinstance(row, dict):
            raise TypeError("Invalid rclone inventory entry")
        if row.get("IsDir"):
            continue
        key, size, mime = row.get("Path"), row.get("Size"), row.get("MimeType", "")
        if (
            not isinstance(key, str)
            or not key
            or type(size) is not int
            or size < 0
            or not isinstance(mime, str)
        ):
            raise ValueError(f"Invalid rclone metadata for {key!r}")
        yield key, size, mime


def write_report(
    site: Path | None, data: Path, inventory: Path | None, output: TextIO
) -> None:
    """List unlinked files, or files absent from the media map if no site is given."""
    if site is not None and not all(
        (site / name).is_file() for name in ("index.html", "sitemap.xml")
    ):
        raise ValueError(f"Expected a built Ormos site at {site}")
    files: dict[str, int] = {}
    for key, size, mime in _objects(inventory):
        if key == "robots.txt":
            continue
        inferred = guess_type(key)[0] or ""
        if mime.lower().startswith("image/") or inferred.startswith("image/"):
            continue
        if key in files:
            raise ValueError(f"Duplicate media key: {key}")
        files[key] = size
    if not files:
        raise ValueError("The inventory contains no non-image files")

    # A mapping records the source. It does not mean a page links to the file.
    originals: dict[str, set[str]] = defaultdict(set)
    for row in read_json_lines(data / "media-urls.jsonl"):
        if row.get("kind") != "media":
            continue
        if target := _media_key(row["target_url"]):
            originals[target].add(row["original_url"])

    known = originals.keys() if site is None else _linked_keys(site)
    missing = files.keys() - known
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("media_url", "extension", "bytes", "original_urls"))
    for key in sorted(missing):
        url = f"{MEDIA_ORIGIN}/{quote(key)}"
        extension = Path(key).suffix.removeprefix(".").lower()
        writer.writerow((url, extension, files[key], " ".join(sorted(originals[key]))))
    logger.info(
        "Found %d %s files out of %d media files",
        len(missing),
        "unmapped" if site is None else "unlinked",
        len(files),
    )


def main() -> None:
    """Compare a complete local site with the media bucket or a saved listing."""
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument(
        "--site", type=Path, help="Find files with no links in this site build"
    )
    target.add_argument(
        "--unmapped",
        action="store_true",
        help="Find files missing from media-urls.jsonl",
    )
    parser.add_argument(
        "--data", type=Path, default=Path("data"), help="Archive data directory"
    )
    parser.add_argument(
        "--inventory",
        type=Path,
        help="Use an rclone lsjson file instead of listing ormosmedia on R2",
    )
    args = parser.parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )
    try:
        write_report(args.site, args.data, args.inventory, sys.stdout)
    except (OSError, TypeError, ValueError, R2ListingError) as error:
        parser.error(str(error))
