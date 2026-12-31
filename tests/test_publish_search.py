"""Test the deployment boundary between immutable index files and current.json."""

from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from azure.core import MatchConditions
from azure.core.exceptions import ResourceModifiedError, ResourceNotFoundError
from msgspec import json

from ormos.publish_search import MANIFEST, Manifest, Snapshot, publish
from ormos.sqlite_search import PACKS


def _packs(root: Path) -> Snapshot:
    files = {}
    for pack in PACKS:
        data = pack.encode()
        (root / pack).write_bytes(data)
        files[pack] = f"packs/{sha256(data).hexdigest()}.pack"
    return Snapshot("a" * 40, files)


def _storage(snapshot: Manifest | None = None) -> tuple[Mock, Mock]:
    container, pointer = Mock(), Mock()
    blobs = {}
    if snapshot is None:
        pointer.download_blob.side_effect = ResourceNotFoundError()
    else:
        pointer.download_blob.return_value.properties.etag = "old"
        pointer.download_blob.return_value.readall.return_value = json.encode(snapshot)
        for version in (snapshot.current, snapshot.previous):
            if version:
                for key, name in version.files.items():
                    blobs[name] = SimpleNamespace(name=name, size=len(key), etag="v1")
    container.list_blobs.return_value = list(blobs.values())

    def upload(name, stream, **kwargs):
        assert kwargs["overwrite"] is False
        data = stream.read()
        assert name == f"packs/{sha256(data).hexdigest()}.pack"
        blobs[name] = SimpleNamespace(name=name, size=len(data), etag="v2")

    container.upload_blob.side_effect = upload
    container.get_blob_client.side_effect = lambda name: (
        pointer if name == MANIFEST else Mock(get_blob_properties=lambda: blobs[name])
    )
    return container, pointer


def test_first_publish_and_retry(tmp_path: Path) -> None:
    """A first upload creates the manifest once all files exist. Repeats reuse them."""
    snapshot = _packs(tmp_path)
    storage, pointer = _storage()
    publish(storage, tmp_path, snapshot.revision)
    assert storage.upload_blob.call_count == len(PACKS)
    assert pointer.upload_blob.call_args.kwargs["overwrite"] is False
    assert json.decode(
        pointer.upload_blob.call_args.args[0], type=Manifest
    ) == Manifest(snapshot)
    storage, pointer = _storage(Manifest(snapshot))
    publish(storage, tmp_path, snapshot.revision)
    storage.upload_blob.assert_not_called()
    pointer.upload_blob.assert_not_called()


def test_changed_files_and_retention(tmp_path: Path) -> None:
    """Keep both useful versions and remove only unreferenced objects we own."""
    snapshot = _packs(tmp_path)
    oldest = "packs/" + "1" * 64 + ".pack"
    previous = Snapshot("f" * 40, {**snapshot.files, PACKS[0]: oldest})
    storage, pointer = _storage(Manifest(snapshot, previous))
    storage.list_blobs.return_value.append(SimpleNamespace(name="packs/other.pack"))
    (tmp_path / PACKS[1]).write_bytes(b"updated index")
    publish(storage, tmp_path, "b" * 40)
    storage.upload_blob.assert_called_once()
    manifest = json.decode(pointer.upload_blob.call_args.args[0], type=Manifest)
    assert manifest.previous == snapshot
    assert manifest.current.revision == "b" * 40
    assert manifest.current.files[PACKS[1]] != snapshot.files[PACKS[1]]
    assert pointer.upload_blob.call_args.kwargs["etag"] == "old"
    assert (
        pointer.upload_blob.call_args.kwargs["match_condition"]
        == MatchConditions.IfNotModified
    )
    storage.delete_blob.assert_called_once_with(
        oldest, etag="v1", match_condition=MatchConditions.IfNotModified
    )


def test_interrupted_upload(tmp_path: Path) -> None:
    """A failed upload leaves all files for the live revision in place."""
    snapshot = _packs(tmp_path)
    storage, pointer = _storage(Manifest(snapshot))
    (tmp_path / PACKS[-1]).write_bytes(b"new")
    storage.upload_blob.side_effect = OSError("interrupted")
    with pytest.raises(OSError, match="interrupted"):
        publish(storage, tmp_path, "c" * 40)
    pointer.upload_blob.assert_not_called()
    storage.delete_blob.assert_not_called()


def test_stale_or_incomplete_snapshot(tmp_path: Path) -> None:
    """Reject missing data and never prune when another publisher wins."""
    snapshot = _packs(tmp_path)
    storage, pointer = _storage(Manifest(snapshot))
    pointer.upload_blob.side_effect = ResourceModifiedError()
    with pytest.raises(ResourceModifiedError):
        publish(storage, tmp_path, "b" * 40)
    storage.delete_blob.assert_not_called()
    (tmp_path / PACKS[-1]).unlink()
    with pytest.raises(ValueError, match="Incomplete"):
        publish(storage, tmp_path, "b" * 40)
    storage.upload_blob.assert_not_called()
