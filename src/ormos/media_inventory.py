"""Refresh and read the two public R2 bucket inventories."""

from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
from collections.abc import Iterator
from contextlib import closing
from http.client import HTTPSConnection
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote, unquote, urlsplit

from .html import IMAGE_ORIGIN, MEDIA_ORIGIN
from .paths import read_json_lines
from .r2_list import R2ListingError, R2ObjectListing

_BUCKETS = {
    "images.jsonl": ("ormosimages", IMAGE_ORIGIN),
    "media.jsonl": ("ormosmedia", MEDIA_ORIGIN),
}
_R2_TAG = re.compile(r"[a-f0-9]{32}(?:-[1-9][0-9]*)?", re.IGNORECASE | re.ASCII)
_CDX = re.compile(r"[A-Z2-7]{32}")
_EMPTY_CDX = "3I42H3S6NNFQ2MSVX7XZKYAYSCX5QBYJ"
logger = logging.getLogger(__name__)


def _objects(bucket: str) -> Iterator[tuple[str, int, str]]:
    account = os.environ.get("ORMOS_R2_ACCOUNT_ID", "")
    if not re.fullmatch("[a-f0-9]{32}", account):
        raise ValueError("Set ORMOS_R2_ACCOUNT_ID to the Cloudflare account ID")
    if token := os.environ.get("ORMOS_R2_LIST_TOKEN"):
        for key, obj in R2ObjectListing(account, bucket, token).objects():
            yield key, obj["ContentLength"], obj["ETag"]
        return

    # The deploy dependency group can also list R2 with existing S3 credentials.
    if not os.environ.get("AWS_ACCESS_KEY_ID") or not os.environ.get(
        "AWS_SECRET_ACCESS_KEY"
    ):
        raise ValueError("Set ORMOS_R2_LIST_TOKEN or supply R2 S3 credentials")
    try:
        import boto3
        from botocore.exceptions import BotoCoreError, ClientError
    except ImportError:
        raise ValueError("Use uv run --group deploy for S3 access") from None
    try:
        client = boto3.client(
            "s3",
            region_name="auto",
            endpoint_url=f"https://{account}.r2.cloudflarestorage.com",
        )
        for page in client.get_paginator("list_objects_v2").paginate(Bucket=bucket):
            for item in page.get("Contents", []):
                yield item["Key"], item["Size"], item["ETag"]
    except (BotoCoreError, ClientError, KeyError) as exc:
        raise R2ListingError(f"Could not list {bucket}: {type(exc).__name__}") from exc


def _records(path: Path) -> Iterator[tuple[str, int, str, str]]:
    previous = ""
    for line, row in enumerate(read_json_lines(path), 1):
        key, size, tag = row.get("key"), row.get("size"), row.get("etag")
        cdx = row.get("cdx")
        if (
            row.keys() != {"key", "size", "etag", "cdx"}
            or not isinstance(key, str)
            or any(part in {"", ".", ".."} for part in key.split("/"))
            or type(size) is not int
            or size < 0
            or not isinstance(tag, str)
            or not _R2_TAG.fullmatch(tag)
        ):
            raise ValueError(f"{path}:{line}: invalid media record")
        if (
            not isinstance(cdx, str)
            or not _CDX.fullmatch(cdx)
            or (size == 0) != (cdx == _EMPTY_CDX)
        ):
            raise ValueError(f"{path}:{line}: invalid CDX digest")
        if key <= previous:
            raise ValueError(f"{path}:{line}: duplicate or out-of-order key {key!r}")
        previous = key
        yield key, size, tag, cdx
    if not previous:
        raise ValueError(f"{path}: empty inventory")


def _object_cdx(origin: str, key: str, size: int, tag: str) -> str:
    """Hash a new Ormos object in memory and verify it against the listing."""
    # Caption keys end in <video hash>.<locale>.<caption hash>.vtt.
    expected = Path(key).stem.rsplit(".", 1)[-1]
    if not re.fullmatch(r"[a-f0-9]{64}", expected):
        raise ValueError(f"Missing SHA-256 in object key {key!r}")
    sha256 = hashlib.sha256()
    sha1 = hashlib.sha1(usedforsecurity=False)
    md5 = hashlib.md5(usedforsecurity=False)
    length = 0
    with closing(HTTPSConnection(urlsplit(origin).netloc, timeout=60)) as conn:
        conn.request("GET", "/" + quote(key), headers={"Accept-Encoding": "identity"})
        with conn.getresponse() as response:
            if response.status != 200:
                raise ValueError(f"{origin}/{key} returned HTTP {response.status}")
            while block := response.read(1024 * 1024):
                length += len(block)
                if length > size:
                    raise ValueError(f"{key} exceeds its listed size")
                sha256.update(block)
                sha1.update(block)
                md5.update(block)
    if length != size or sha256.hexdigest() != expected:
        raise ValueError(f"Size or SHA-256 mismatch for {key}")
    if "-" not in tag and md5.hexdigest() != tag.lower():
        raise ValueError(f"ETag mismatch for {key}")
    return base64.b32encode(sha1.digest()).decode("ascii")


def refresh(directory: Path) -> None:
    """Stage and validate both listings before replacing either inventory."""
    directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory) as work:
        for name, (bucket, origin) in _BUCKETS.items():
            path = Path(work) / name
            # R2 omits the payload digest. Only carry it over for unchanged files.
            previous = directory / name
            known = {}
            if previous.exists():
                known = {
                    (key, size, tag): cdx for key, size, tag, cdx in _records(previous)
                }
            logger.info("Listing %s", bucket)
            with path.open("w", encoding="utf-8", newline="\n") as stream:
                for key, size, etag in _objects(bucket):
                    if key == "robots.txt":
                        continue
                    tag = etag.removeprefix('"').removesuffix('"')
                    digest = known.get((key, size, tag))
                    if digest is None:
                        logger.info("Reading %s/%s for its CDX digest", origin, key)
                        digest = _object_cdx(origin, key, size, tag)
                    row = {"key": key, "size": size, "etag": tag, "cdx": digest}
                    stream.write(
                        json.dumps(row, separators=(",", ":"), ensure_ascii=False)
                        + "\n"
                    )
            count = sum(1 for _ in _records(path))
            logger.info("Listed %d objects in %s", count, bucket)
        for name in _BUCKETS:
            (Path(work) / name).replace(directory / name)


def check(directory: Path, media_map: Path | None = None) -> None:
    """Validate both inventories and optionally check the media map offline."""
    available: dict[str, set[str]] = {}
    for name, (_, origin) in _BUCKETS.items():
        available[urlsplit(origin).netloc] = {
            key for key, size, _, _ in _records(directory / name) if size
        }
    if media_map is None:
        return
    for row in read_json_lines(media_map):
        target = row.get("target_url")
        if not isinstance(target, str) or not target:
            raise ValueError(f"{media_map}: missing target_url")
        parts = urlsplit(target)
        keys = available.get(parts.hostname or "")
        if keys is not None and unquote(parts.path).removeprefix("/") not in keys:
            raise ValueError(f"{media_map}: no nonempty inventory entry for {target}")


class MediaIndex:
    """Keep every public URL for each known file digest."""

    def __init__(self, directory: Path) -> None:
        """Read the checked-in inventories without contacting R2."""
        self.matches: dict[tuple[int, str], list[str]] = {}
        self.cdx: dict[str, list[str]] = {}
        self.multipart_sizes: set[int] = set()
        for name, (_, origin) in _BUCKETS.items():
            for key, size, tag, cdx in _records(directory / name):
                if not size:
                    continue
                url = f"{origin}/{quote(key)}"
                self.cdx.setdefault(cdx, []).append(url)
                if "-" in tag:
                    # A multipart ETag is not a checksum of the complete file.
                    self.multipart_sizes.add(size)
                else:
                    self.matches.setdefault((size, tag.lower()), []).append(url)

    def by_cdx(self, digest: str) -> list[str]:
        """Search by the Base32 SHA-1 in a Wayback CDX record."""
        if not _CDX.fullmatch(digest):
            raise ValueError("Expected a 32-character Base32 CDX digest")
        return self.cdx.get(digest, [])
