"""Publish one complete SQLite snapshot to a private Azure Blob container."""

from __future__ import annotations

import argparse
import logging
import re
from hashlib import sha256
from pathlib import Path

from azure.core import MatchConditions
from azure.core.exceptions import ResourceNotFoundError
from azure.identity import AzureCliCredential
from azure.storage.blob import ContainerClient, ContentSettings
from msgspec import Struct, json

from .sqlite_search import PACKS

logger = logging.getLogger(__name__)
MANIFEST = "current.json"
OBJECT = re.compile(r"packs/[a-f0-9]{64}\.pack")


class Snapshot(Struct):
    """Map each index name to its immutable blob."""

    revision: str
    files: dict[str, str]


class Manifest(Struct):
    """Keep the last distinct snapshot available to readers during a deployment."""

    current: Snapshot
    previous: Snapshot | None = None


def _object_name(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            digest.update(block)
    return f"packs/{digest.hexdigest()}.pack"


def publish(container: ContainerClient, directory: Path, revision: str) -> None:
    """Upload missing files and switch the entire snapshot in a single write."""
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Expected a full Git commit ID")
    paths = [directory / name for name in PACKS]
    if not all(p.is_file() and p.stat().st_size for p in paths):
        raise ValueError("Incomplete SQLite snapshot")
    current = Snapshot(revision, {p.name: _object_name(p) for p in paths})
    pointer = container.get_blob_client(MANIFEST)
    try:
        download = pointer.download_blob()
    except ResourceNotFoundError:
        old = None
        etag = None
    else:
        etag = download.properties.etag
        old = json.decode(download.readall(), type=Manifest)

    # The deployment workflow serializes publishers. Only collect objects that
    # existed before this upload, never unrelated files in the container.
    existing = {
        blob.name: blob
        for blob in container.list_blobs(name_starts_with="packs/")
        if OBJECT.fullmatch(blob.name)
    }
    for path in paths:
        name = current.files[path.name]
        blob = existing.get(name)
        if blob is None:
            logger.info("Uploading %s", path.name)
            with path.open("rb") as stream:
                container.upload_blob(
                    name,
                    stream,
                    overwrite=False,
                    validate_content=True,
                    max_concurrency=4,
                )
            blob = container.get_blob_client(name).get_blob_properties()
            existing[name] = blob
        if blob.size != path.stat().st_size:
            raise ValueError(f"Unexpected size for {path.name}")

    previous = None
    if old:
        previous = old.previous if old.current.files == current.files else old.current
    manifest = Manifest(current, previous)
    if manifest != old:
        settings = ContentSettings(
            content_type="application/json", cache_control="no-store"
        )
        if etag is None:
            pointer.upload_blob(
                json.encode(manifest), overwrite=False, content_settings=settings
            )
        else:
            pointer.upload_blob(
                json.encode(manifest),
                overwrite=True,
                content_settings=settings,
                etag=etag,
                match_condition=MatchConditions.IfNotModified,
            )
        logger.info("Published the search index for %s", revision)

    keep = set(current.files.values())
    if previous:
        keep.update(previous.files.values())
    for name in existing.keys() - keep:
        container.delete_blob(
            name,
            etag=existing[name].etag,
            match_condition=MatchConditions.IfNotModified,
        )


def main() -> None:
    """Use the Azure CLI session that GitHub Actions opened via OIDC."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--account", required=True)
    parser.add_argument("--container", required=True)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    logging.getLogger("azure").setLevel(logging.WARNING)
    if not re.fullmatch("[a-z0-9]{3,24}", args.account):
        parser.error("Expected an Azure storage account name")
    with ContainerClient(
        f"https://{args.account}.blob.core.windows.net",
        args.container,
        credential=AzureCliCredential(),
    ) as client:
        publish(client, args.directory, args.revision)


if __name__ == "__main__":
    main()
