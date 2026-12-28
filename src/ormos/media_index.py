"""Find Ormos copies of Wizards media by URL or Wayback digest."""

from __future__ import annotations

import argparse
import csv
import logging
import sys
from collections.abc import Iterator
from contextlib import ExitStack
from datetime import datetime, timezone
from http.client import HTTPException
from pathlib import Path
from typing import TextIO

from .media_inventory import MediaIndex, check, refresh
from .media_lookup import Headers, header_cache, lookup, source_url
from .r2_list import R2ListingError

logger = logging.getLogger(__name__)


def _urls(path: Path) -> Iterator[str]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        if path.suffix.lower() == ".csv":
            rows = csv.DictReader(stream)
            if "original_url" not in (rows.fieldnames or []):
                raise ValueError(f"{path}: expected an original_url column")
            for row in rows:
                if url := (row["original_url"] or "").strip():
                    yield url
        else:
            for line in stream:
                if line.strip():
                    yield line.strip()


def _batch(index: MediaIndex, urls: list[str], output: TextIO, *, force: bool) -> int:
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(
        (
            "original_url",
            "result",
            "http_status",
            "bytes",
            "etag",
            "last_modified",
            "checked_at",
            "ormos_url",
            "error",
        )
    )
    seen: dict[str, Headers] = {}
    errors = 0
    with header_cache() as db:
        for count, url in enumerate(urls, 1):
            try:
                address = source_url(url)
                if address not in seen:
                    seen[address] = lookup(address, db, refresh=force)
                headers = seen[address]
            except (OSError, HTTPException, ValueError) as exc:
                writer.writerow((url, "error", "", "", "", "", "", "", str(exc)))
                errors += 1
                continue
            result, targets = headers.match(index)
            for target in targets or [""]:
                writer.writerow(
                    (
                        url,
                        result,
                        headers.status,
                        headers.length,
                        headers.etag,
                        headers.modified,
                        datetime.fromtimestamp(
                            headers.checked, timezone.utc
                        ).isoformat(),
                        target,
                        "",
                    )
                )
            if headers.status == 429:
                raise ValueError(
                    "Wizards rate limit reached. Retry the batch later using the cache."
                )
            if result == "error":
                errors += 1
            if count % 1000 == 0:
                logger.info("Processed %d input URLs", count)
    if errors:
        logger.warning("Could not look up %d URLs", errors)
    return int(bool(errors))


def main() -> int:
    """Run the refresh, check or lookup command."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--index",
        type=Path,
        default=Path("data/media-index"),
        help="Directory for the two Ormos inventories",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "refresh", help="List both R2 buckets and read new or changed Ormos files"
    )
    validate = commands.add_parser("check", help="Validate the inventories offline")
    validate.add_argument(
        "--media-map",
        type=Path,
        help="Also require a file for every Ormos media target",
    )
    query = commands.add_parser("lookup", help="Find all Ormos URLs for a Wizards file")
    inputs = query.add_mutually_exclusive_group(required=True)
    inputs.add_argument("url", nargs="?", help="A direct or Wayback URL")
    inputs.add_argument(
        "--cdx",
        "--digest",
        metavar="DIGEST",
        help="Look up a Wayback CDX digest offline",
    )
    inputs.add_argument(
        "--input", type=Path, help="One URL per line or a CSV with original_url"
    )
    query.add_argument(
        "--output", type=Path, help="Write batch CSV to this file instead of stdout"
    )
    query.add_argument(
        "--refresh", action="store_true", help="Ignore cached Wizards headers"
    )
    args = parser.parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )
    try:
        if args.command == "refresh":
            refresh(args.index)
            return 0
        if args.command == "check":
            check(args.index, args.media_map)
            return 0
        index = MediaIndex(args.index)
        if args.input:
            urls = list(_urls(args.input))
            with ExitStack() as stack:
                output = sys.stdout
                if args.output:
                    if args.output.exists() and args.input.samefile(args.output):
                        parser.error("Choose a different file for --output")
                    output = stack.enter_context(
                        args.output.open("w", encoding="utf-8", newline="")
                    )
                return _batch(index, urls, output, force=args.refresh)
        if args.output:
            parser.error("--output requires --input")
        if args.cdx is not None:
            if args.refresh:
                parser.error("--refresh only applies to Wizards URLs")
            targets = index.by_cdx(args.cdx)
            if not targets:
                print("No indexed file has this CDX digest", file=sys.stderr)
                return 1
        else:
            address = source_url(args.url)
            with header_cache() as db:
                headers = lookup(address, db, refresh=args.refresh)
            result, targets = headers.match(index)
            if not targets:
                print(f"{result} (HTTP {headers.status})", file=sys.stderr)
                return 1
        for target in targets:
            print(target)
        return 0
    except (OSError, ValueError, HTTPException, R2ListingError, csv.Error) as exc:
        parser.error(str(exc))
