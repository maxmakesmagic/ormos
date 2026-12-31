"""Exercise archive deployments against an in-memory R2 client."""

import json
import logging
import os
from base64 import b64encode
from collections.abc import Iterator
from dataclasses import replace
from hashlib import md5, sha256
from io import BytesIO, StringIO
from pathlib import Path
from typing import TYPE_CHECKING, Any, cast
from unittest.mock import MagicMock
from zipfile import ZipFile

import pytest
from botocore.awsrequest import AWSPreparedRequest
from botocore.exceptions import ClientError

from ormos.deploy import (
    INVENTORY,
    REMOVED,
    STATE_KEY,
    UPLOAD,
    R2Deployment,
    _deployment,
    _parallel,
    main,
)
from ormos.paths import read_json_lines, write_html
from ormos.r2_list import R2ListingError
from ormos.upload_plan import BuildInventory, SiteObject

if TYPE_CHECKING:
    from mypy_boto3_s3 import S3Client

    from ormos.r2_list import R2ListedObject, R2ObjectListing

STATE_BUCKET = "test-state"
SITE_BUCKET = "test-site"
KEEP = "index.html"
RESTORE = "restore.html"
STALE = "stale.html"


def _archive_objects(payload: bytes) -> dict[str, list[str]]:
    with ZipFile(BytesIO(payload)) as archive:
        return {
            name: [json.loads(line)["key"] for line in archive.read(name).splitlines()]
            for name in archive.namelist()
        }


class _FakeR2:
    def __init__(self, records: list[SiteObject]) -> None:
        rows = StringIO()
        for record in records:
            record.write(rows)
        payload = BytesIO()
        with ZipFile(payload, "w") as archive:
            archive.writestr(INVENTORY, rows.getvalue())
        self.state = payload.getvalue()
        self.state_reads = 0
        self.etag = '"state-0"'
        self.objects = {
            record.key: {
                "ETag": f'"{record.sha256}"',
                "ContentLength": record.size,
                "ContentType": record.content_type,
                "CacheControl": record.cache_control,
                "Metadata": {"sha256": record.sha256},
            }
            for record in records
        }
        self.saved_states: list[dict[str, list[str]]] = []
        self.deleted: list[str] = []
        self.uploaded: list[str] = []
        self.site_requests: list[tuple[str, str]] = []
        self.conditions: list[tuple[str, str | None, str | None]] = []
        self.fail_deleting: str | None = None
        self.get_paginator = MagicMock()

    def inventory(self) -> dict[str, SiteObject]:
        """Read the committed objects."""
        with ZipFile(BytesIO(self.state)) as archive:
            rows = archive.read(INVENTORY).splitlines()
        return {row["key"]: SiteObject.from_row(row) for row in map(json.loads, rows)}

    def get_object(self, *, Bucket: str, Key: str) -> dict[str, object]:
        """Return the saved deployment state."""
        assert (Bucket, Key) == (STATE_BUCKET, STATE_KEY)
        self.state_reads += 1
        return {"ETag": self.etag, "Body": BytesIO(self.state)}

    def head_object(self, *, Bucket: str, Key: str) -> dict[str, object]:
        """Report the current metadata or an object miss."""
        assert Bucket == SITE_BUCKET
        self.site_requests.append(("HEAD", Key))
        if Key not in self.objects:
            raise ClientError(
                {
                    "Error": {"Code": "NotFound", "Message": "Object does not exist"},
                    "ResponseMetadata": {
                        "HTTPStatusCode": 404,
                        "RequestId": "",
                        "HostId": "",
                        "HTTPHeaders": {},
                        "RetryAttempts": 0,
                    },
                },
                "HeadObject",
            )
        return self.objects[Key]

    def put_object(self, **request: Any) -> dict[str, str]:
        """Save a new state archive or apply a conditional site write."""
        payload = request["Body"].read()
        assert request["ContentLength"] == len(payload)
        key = request["Key"]
        if request["Bucket"] == STATE_BUCKET:
            assert key == STATE_KEY
            assert request["IfMatch"] == self.etag
            self.state = payload
            self.saved_states.append(_archive_objects(payload))
            self.etag = f'"state-{len(self.saved_states)}"'
            return {"ETag": self.etag}
        assert request["Bucket"] == SITE_BUCKET
        assert key in self.saved_states[-1][UPLOAD]
        self.site_requests.append(("PUT", key))
        match = request.get("IfMatch")
        none_match = request.get("IfNoneMatch")
        old = self.objects.get(key)
        self.conditions.append((key, match, none_match))
        assert (match is not None) != (none_match is not None)
        condition_met = (
            old is None
            if none_match == "*"
            else old is not None and old["ETag"] == match
        )
        if not condition_met:
            raise ClientError(
                {
                    "Error": {"Code": "PreconditionFailed"},
                    "ResponseMetadata": {"HTTPStatusCode": 412},
                },
                "PutObject",
            )
        etag = f'"{md5(payload, usedforsecurity=False).hexdigest()}"'
        self.objects[key] = {
            "ETag": etag,
            "ContentLength": len(payload),
            "ContentType": request["ContentType"],
            "CacheControl": request["CacheControl"],
            "Metadata": request["Metadata"],
        }
        self.uploaded.append(key)
        return {"ETag": etag}

    def delete_objects(
        self, *, Bucket: str, Delete: dict[str, Any], **_: object
    ) -> dict[str, list[dict[str, str]]]:
        """Delete objects and report per-key errors for a failed item."""
        assert Bucket == SITE_BUCKET
        assert Delete["Quiet"]
        assert 1 <= len(Delete["Objects"]) <= 1_000
        assert {item["Key"] for item in Delete["Objects"]} <= set(
            self.saved_states[-1][REMOVED]
        )
        errors = []
        for item in Delete["Objects"]:
            key = item["Key"]
            if key == self.fail_deleting:
                errors.append({"Key": key, "Code": "InternalError"})
                continue
            self.objects.pop(key)
            self.deleted.append(key)
        return {"Errors": errors} if errors else {}

    def run(
        self,
        site: Path,
        output: Path,
        *,
        apply: bool,
        inventory: Path | None = None,
        listing: "R2ObjectListing | None" = None,
    ) -> None:
        """Run the normal deployment entry point with this client."""
        deployment = R2Deployment(
            cast("S3Client", self), STATE_BUCKET, SITE_BUCKET, listing=listing
        )
        deployment.run(site, output, apply=apply, inventory=inventory)


@pytest.fixture
def archive(tmp_path: Path) -> tuple[_FakeR2, Path]:
    """Seed a site and a previous inventory with two additional files."""
    previous = tmp_path / "previous"
    previous.mkdir()
    records = []
    for key in (KEEP, RESTORE, STALE):
        (previous / key).write_text(key, encoding="utf-8")
        records.append(SiteObject.from_file(previous, key, None))
    site = tmp_path / "site"
    site.mkdir()
    (site / KEEP).write_text(KEEP, encoding="utf-8")
    return _FakeR2(records), site


def test_html_compression_updates_metadata_once(tmp_path: Path) -> None:
    """Allow edge compression without changing HTML bytes or static asset metadata."""
    site = tmp_path / "site"
    site.mkdir()
    html = write_html(site / KEEP, "<h1>Ormos</h1>")
    (site / "archive.css").write_text("html {}")
    css = SiteObject.from_file(site, "archive.css", None)
    old = SiteObject.from_row(
        {
            "key": KEEP,
            "size": html.size,
            "sha256": html.sha256,
            "content_type": "text/html",
        }
    )
    assert old.cache_control == "public, max-age=300, no-transform"
    client = _FakeR2([css, old])
    candidate = tmp_path / INVENTORY
    BuildInventory(site).write(candidate, {"/": html}, {})
    client.run(site, tmp_path / "apply", inventory=candidate, apply=True)
    assert client.uploaded == [KEEP]
    assert client.objects[KEEP]["CacheControl"] == "public, max-age=300"
    assert client.inventory()[KEEP].sha256 == html.sha256
    assert client.inventory()["archive.css"] == css
    client.site_requests.clear()
    client.run(site, tmp_path / "repeat", apply=True)
    assert not client.site_requests


def test_dry_plan_reports_removals_without_mutating_r2(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Record removed files in the plan and keep the deployment untouched."""
    client, site = archive
    output = tmp_path / "plan"
    client.run(site, output, apply=False)

    assert [row["key"] for row in read_json_lines(output / REMOVED)] == [RESTORE, STALE]
    assert set(client.objects) == {KEEP, RESTORE, STALE}
    assert not (client.saved_states or client.deleted or client.uploaded)


def test_generated_inventory_matches_scan_and_skips_unchanged_objects(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Compare both plans and count R2 requests across a deploy and a repeat."""
    client, site = archive
    deployment = R2Deployment(client, STATE_BUCKET, SITE_BUCKET)
    candidate = tmp_path / INVENTORY
    updated = write_html(site / RESTORE, "café")
    added = write_html(site / "new.html", "new")
    BuildInventory(site).write(
        candidate, {"/restore.html": updated, "/new.html": added}, {}
    )
    scan, dry, apply = (tmp_path / name for name in ("scan", "dry", "apply"))
    deployment.run(site, scan, apply=False)
    deployment.plan_inventory(candidate, dry)
    assert client.state_reads == 2
    assert not client.site_requests and not client.saved_states
    deployment.run(site, apply, inventory=candidate, apply=True)
    for name in (INVENTORY, UPLOAD, REMOVED):
        assert (
            (scan / name).read_bytes()
            == (dry / name).read_bytes()
            == (apply / name).read_bytes()
        )
    assert client.state_reads == 3
    assert len(client.saved_states) == 2
    assert sorted(client.uploaded) == ["new.html", RESTORE]
    assert client.deleted == [STALE]
    assert not any(key == KEEP for _, key in client.site_requests)

    client.site_requests.clear()
    deployment.run(site, tmp_path / "repeat", inventory=candidate, apply=True)
    assert client.state_reads == 4
    assert not client.site_requests
    assert len(client.saved_states) == 2


@pytest.mark.parametrize(
    "change", ["omitted", "removed", "resized", "redirect", "symlink", "edited"]
)
def test_reject_mismatched_inventory_before_writing(
    tmp_path: Path, archive: tuple[_FakeR2, Path], change: str
) -> None:
    """Never turn an incomplete inventory or unexpected file into a deletion."""
    client, site = archive
    candidate = tmp_path / INVENTORY
    BuildInventory(site).write(candidate, {}, {})
    if change == "omitted":
        (site / RESTORE).write_text("extra")
    elif change == "removed":
        (site / KEEP).unlink()
    elif change == "resized":
        (site / KEEP).write_text("new size")
    elif change == "redirect":
        row = json.loads(candidate.read_bytes())
        candidate.write_text(json.dumps({**row, "redirect": "/elsewhere"}))
    elif change == "symlink":
        (site / "link").symlink_to(site / KEEP)
    candidate.touch()
    if change == "edited":
        updated = candidate.stat().st_mtime_ns + 1_000_000_000
        os.utime(site / KEEP, ns=(updated, updated))
    with pytest.raises(ValueError, match="inventory|Inventory|regular site file"):
        client.run(site, tmp_path / "plan", apply=True, inventory=candidate)
    assert not client.saved_states and not client.site_requests


def test_inventory_alone_cannot_publish(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Require the local site even when an inventory is supplied."""
    monkeypatch.setattr(
        "sys.argv",
        [
            "ormos-deploy",
            "--inventory",
            str(tmp_path / INVENTORY),
            "--output",
            str(tmp_path / "plan"),
            "--apply",
        ],
    )
    with pytest.raises(SystemExit) as exit_info:
        main()
    assert exit_info.value.code == 2


def test_apply_commits_a_deletion_only_deployment(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Journal removed files before deleting them and commit the new inventory."""
    client, site = archive
    unmanaged = "outside-inventory.html"
    client.objects[unmanaged] = client.objects[KEEP].copy()
    client.run(site, tmp_path / "plan", apply=True)

    assert client.saved_states[0][REMOVED] == [RESTORE, STALE]
    assert client.saved_states[-1] == {INVENTORY: [KEEP]}
    assert set(client.objects) == {KEEP, unmanaged}
    assert client.deleted == [RESTORE, STALE]
    assert not client.uploaded


def test_apply_preserves_an_object_that_differs_from_the_inventory(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Stop before deleting a batch when a live object changed outside a deploy."""
    client, site = archive
    client.objects[STALE]["Metadata"] = {"sha256": "different"}

    with pytest.raises(ValueError, match=f"deployment inventory: {STALE}"):
        client.run(site, tmp_path / "plan", apply=True)

    assert not client.deleted
    assert _archive_objects(client.state)[REMOVED] == [RESTORE, STALE]


@pytest.fixture
def directory_removal(tmp_path, monkeypatch):
    """Exercise multiple batches and leave an unmanaged file under the prefix."""
    monkeypatch.setattr("ormos.deploy.DELETE_BATCH_SIZE", 2)
    site = tmp_path / "site"
    site.mkdir()
    (site / KEEP).write_text(KEEP)
    keep = SiteObject.from_file(site, KEEP, None)
    targets = [replace(keep, key=f"old/{name}") for name in ("a", "b", "c")]
    client = _FakeR2([keep, *targets])
    client.objects["old/absent-from-plan"] = client.objects[KEEP].copy()
    return client, site


def test_remove_directory_in_batches(tmp_path, directory_removal):
    """Read one metadata stream, delete only planned keys and verify the prefix."""
    client, site = directory_removal
    listing = MagicMock()

    def metadata(*, prefix):
        assert prefix == "old/"
        for key in sorted(client.objects):
            if key.startswith(prefix):
                if key == "old/c":
                    assert client.deleted == ["old/a", "old/b"]
                yield key, client.objects[key]

    listing.objects.side_effect = metadata
    paginator = client.get_paginator.return_value
    paginator.paginate.return_value = [
        {"IsTruncated": False, "Contents": [{"Key": "old/absent-from-plan"}]},
    ]
    client.run(site, tmp_path / "plan", apply=True, listing=listing)
    listing.objects.assert_called_once_with(prefix="old/")
    client.get_paginator.assert_called_once_with("list_objects_v2")
    paginator.paginate.assert_called_once_with(Bucket=SITE_BUCKET, Prefix="old/")
    assert client.deleted == ["old/a", "old/b", "old/c"]
    assert not client.site_requests
    assert set(client.objects) == {KEEP, "old/absent-from-plan"}
    assert client.saved_states[-1] == {INVENTORY: [KEEP]}


def test_interrupted_removal_listing_checks_only_unknown_keys(
    tmp_path, directory_removal
):
    """Use HEAD for unconfirmed keys and skip a file that is already gone."""
    client, site = directory_removal
    del client.objects["old/b"]

    def interrupted():
        yield "old/a", client.objects["old/a"]
        raise R2ListingError("test interruption")

    listing = MagicMock()
    listing.objects.return_value = interrupted()
    client.get_paginator.return_value.paginate.return_value = [{"IsTruncated": False}]
    client.run(site, tmp_path / "plan", apply=True, listing=listing)
    assert client.deleted == ["old/a", "old/c"]
    assert client.site_requests == [("HEAD", "old/b"), ("HEAD", "old/c")]


def test_batched_removal_stops_on_drift(tmp_path, directory_removal):
    """Confirm suspect metadata with HEAD before deleting anything in the batch."""
    client, site = directory_removal
    client.objects["old/b"]["CacheControl"] = "no-store"
    listing = MagicMock()
    listing.objects.return_value = (item for item in sorted(client.objects.items()))
    with pytest.raises(ValueError, match="deployment inventory: old/b"):
        client.run(site, tmp_path / "plan", apply=True, listing=listing)
    assert client.site_requests == [("HEAD", "old/b")]
    assert not client.deleted
    assert REMOVED in _archive_objects(client.state)


@pytest.mark.parametrize(
    "pages, error",
    [
        ([{"IsTruncated": True}], "Incomplete R2 listing"),
        ([{"IsTruncated": False, "KeyCount": 1}], "Incomplete R2 listing"),
        (
            [
                {"IsTruncated": True},
                {"IsTruncated": False, "Contents": [{"Key": "old/c"}]},
            ],
            "after deletion: old/c",
        ),
    ],
)
def test_failed_removal_verification_keeps_the_journal(
    tmp_path, directory_removal, pages, error
):
    """Require a complete scan and stop if a later page still lists a deleted key."""
    client, site = directory_removal
    listing = MagicMock()
    listing.objects.return_value = (item for item in sorted(client.objects.items()))
    client.get_paginator.return_value.paginate.return_value = pages
    with pytest.raises(ValueError, match=error):
        client.run(site, tmp_path / "plan", apply=True, listing=listing)
    assert REMOVED in _archive_objects(client.state)


def test_apply_recovers_a_partial_delete_before_restoring_a_file(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Reconcile missing keys so a later build can publish them again."""
    client, site = archive
    client.fail_deleting = STALE
    with pytest.raises(ValueError, match="InternalError"):
        client.run(site, tmp_path / "failed-plan", apply=True)

    assert _archive_objects(client.state)[REMOVED] == [RESTORE, STALE]
    assert set(client.objects) == {KEEP, STALE}
    client.fail_deleting = None
    (site / RESTORE).write_text(RESTORE, encoding="utf-8")
    output = tmp_path / "retry-plan"
    candidate = tmp_path / INVENTORY
    BuildInventory(site).write(candidate, {}, {})
    client.run(site, output, apply=True, inventory=candidate)

    assert [row["key"] for row in read_json_lines(output / UPLOAD)] == [RESTORE]
    assert client.uploaded == [RESTORE]
    assert client.deleted == [RESTORE, STALE]
    assert _archive_objects(client.state) == {INVENTORY: [KEEP, RESTORE]}


def test_small_directory_removals_share_a_delete_batch(tmp_path):
    """Keep scattered removals together and avoid a listing per directory."""
    site = tmp_path / "site"
    site.mkdir()
    (site / KEEP).write_text(KEEP)
    keep = SiteObject.from_file(site, KEEP, None)
    records = [replace(keep, key=f"{name}/old") for name in ("one", "two")]
    client = _FakeR2([keep, *records])
    listing = MagicMock()
    delete = MagicMock(wraps=client.delete_objects)
    client.delete_objects = delete
    client.run(site, tmp_path / "plan", apply=True, listing=listing)
    listing.objects.assert_not_called()
    client.get_paginator.assert_not_called()
    delete.assert_called_once()
    assert client.deleted == ["one/old", "two/old"]
    for record in records:
        assert client.site_requests.count(("HEAD", record.key)) == 2


def test_upload_worker_override_only_applies_to_publishing(
    tmp_path, archive, monkeypatch
):
    """Use the larger pool for uploads but keep the usual readback limit."""
    client, site = archive
    (site / "new.html").write_text("new")
    monkeypatch.setattr("ormos.deploy.BATCH_READBACK_MIN_UPLOADS", 1)
    parallel = MagicMock(wraps=_parallel)
    monkeypatch.setattr("ormos.deploy._parallel", parallel)
    listing = MagicMock()
    listing.objects.return_value = MagicMock()
    deployment = R2Deployment(
        client, STATE_BUCKET, SITE_BUCKET, listing=listing, upload_workers=256
    )
    deployment.run(site, tmp_path / "plan", apply=True)
    assert [call.kwargs["workers"] for call in parallel.call_args_list] == [256, 32]
    assert ("HEAD", "new.html") in client.site_requests


def test_upload_worker_override_sizes_the_s3_connection_pool(monkeypatch):
    """Keep enough connections for both reads and writes."""
    monkeypatch.setenv("ORMOS_R2_ACCOUNT_ID", "0" * 32)
    monkeypatch.setenv("ORMOS_R2_STATE_BUCKET", STATE_BUCKET)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test-key")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test-secret")
    deployment = _deployment(upload_workers=256)
    assert deployment.workers == 32
    assert deployment.client.meta.config.max_pool_connections == 256
    assert _deployment(workers=8).client.meta.config.max_pool_connections == 8


def test_upload_workers_must_be_positive(tmp_path, monkeypatch):
    """Fail before connecting to R2 if the upload pool cannot start."""
    monkeypatch.setattr(
        "sys.argv",
        [
            "ormos-deploy",
            "--site",
            ".",
            "--output",
            str(tmp_path),
            "--upload-workers",
            "0",
        ],
    )
    with pytest.raises(SystemExit) as failure:
        main()
    assert failure.value.code == 2


def test_unbatched_uploads_check_metadata_and_condition_updates(
    tmp_path: Path, archive: tuple[_FakeR2, Path]
) -> None:
    """Create without preflight, then use HEAD before and after an update."""
    client, site = archive
    key = "new.html"
    path = site / key
    path.write_text("first", encoding="utf-8")
    client.run(site, tmp_path / "first-plan", apply=True)

    assert client.conditions == [(key, None, "*")]
    assert [request for request in client.site_requests if request[1] == key] == [
        ("PUT", key),
        ("HEAD", key),
    ]
    first = client.objects[key]["ETag"]

    path.write_text("second", encoding="utf-8")
    client.site_requests.clear()
    client.run(site, tmp_path / "second-plan", apply=True)
    assert client.conditions[-1] == (key, first, None)
    assert client.site_requests == [("HEAD", key), ("PUT", key), ("HEAD", key)]
    assert client.inventory()[key] == SiteObject.from_file(site, key, None)


@pytest.mark.parametrize("already_uploaded", [True, False])
def test_conditional_upload_conflict_checks_the_live_metadata(
    tmp_path: Path, archive: tuple[_FakeR2, Path], already_uploaded: bool
) -> None:
    """Accept a matching prior upload and preserve an unrelated object."""
    client, site = archive
    key = "new.html"
    path = site / key
    path.write_text("target", encoding="utf-8")
    record = SiteObject.from_file(site, key, None)
    client.objects[key] = {
        **client.objects[KEEP],
        "ContentLength": record.size,
        "Metadata": {"sha256": record.sha256 if already_uploaded else "other"},
    }

    if already_uploaded:
        client.run(site, tmp_path / "plan", apply=True)
        assert client.inventory()[key] == record
    else:
        with pytest.raises(ValueError, match=f"deployment inventory: {key}"):
            client.run(site, tmp_path / "plan", apply=True)
        assert _archive_objects(client.state)[UPLOAD] == [key]
    assert client.conditions == [(key, None, "*")]
    assert [request for request in client.site_requests if request[1] == key] == [
        ("PUT", key),
        ("HEAD", key),
    ]
    assert not client.uploaded


def test_put_conflict_reports_safe_request_details(
    tmp_path: Path,
    archive: tuple[_FakeR2, Path],
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Report an R2 conflict and leave the upload for normal recovery."""
    client, site = archive
    key = "private-key.html"
    (site / key).write_text("test", encoding="utf-8")
    put = client.put_object

    def conflict(**request):
        if request["Bucket"] == STATE_BUCKET:
            return put(**request)
        client.site_requests.append(("PUT", request["Key"]))
        raise ClientError(
            {
                "Error": {"Code": "PutConflict", "Message": "private-message"},
                "ResponseMetadata": {
                    "HTTPStatusCode": 409,
                    "RequestId": "request-1",
                    "HTTPHeaders": {
                        "cf-ray": "abcd-LHR",
                        "authorization": "private-token",
                    },
                    "RetryAttempts": 2,
                },
            },
            "PutObject",
        )

    monkeypatch.setattr(client, "put_object", conflict)
    monkeypatch.setattr(
        "ormos.deploy._deployment",
        lambda **kwargs: R2Deployment(client, STATE_BUCKET, SITE_BUCKET),
    )
    monkeypatch.setattr(
        "sys.argv",
        [
            "ormos-deploy",
            "--site",
            str(site),
            "--output",
            str(tmp_path / "plan"),
            "--apply",
        ],
    )
    assert main() == 1
    assert caplog.text.count("R2 PutObject failed") == 1
    assert "target=site condition=If-None-Match bytes=4" in caplog.text
    assert f"key_sha256={sha256(key.encode()).hexdigest()}" in caplog.text
    assert (
        "HTTP 409 code=PutConflict request_id=request-1 cf-ray=abcd-LHR retries=2"
        in caplog.text
    )
    assert "private-" not in caplog.text
    assert client.site_requests == [("PUT", key)]
    assert _archive_objects(client.state)[UPLOAD] == [key]


@pytest.mark.parametrize("interrupted_listing", [False, True])
def test_batched_uploads_list_before_and_after_writes(
    tmp_path: Path,
    archive: tuple[_FakeR2, Path],
    monkeypatch: pytest.MonkeyPatch,
    interrupted_listing: bool,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Check the existing upload in both scans and use HEAD for the missing row."""
    client, site = archive
    unlisted = "new.html"
    caplog.set_level(logging.INFO, logger="ormos.deploy")
    (site / KEEP).write_text("updated", encoding="utf-8")
    (site / unlisted).write_text(unlisted, encoding="utf-8")
    previous_etag = client.objects[KEEP]["ETag"]
    uploads_at_listing: list[set[str]] = []
    monkeypatch.setattr("ormos.deploy.BATCH_READBACK_MIN_UPLOADS", 1)

    class Listing:
        def objects(self) -> Iterator[tuple[str, "R2ListedObject"]]:
            uploads_at_listing.append(set(client.uploaded))
            for key in sorted(client.objects.keys() - {unlisted}):
                yield key, cast("R2ListedObject", client.objects[key])
            if client.uploaded and interrupted_listing:
                raise R2ListingError("Readback stopped before the new object")

    client.run(
        site, tmp_path / "plan", apply=True, listing=cast("R2ObjectListing", Listing())
    )
    assert uploads_at_listing == [set(), {KEEP, unlisted}]
    assert set(client.conditions) == {
        (KEEP, previous_etag, None),
        (unlisted, None, "*"),
    }
    assert ("HEAD", KEEP) not in client.site_requests
    assert client.site_requests.count(("HEAD", unlisted)) == 1
    assert "Checking 1 of 2 uploads with S3 HEAD" in caplog.text
    assert ("unseen_keys=1" in caplog.text) == interrupted_listing
    assert ("Readback stopped" in caplog.text) == interrupted_listing
    assert set(client.inventory()) == {KEEP, unlisted}


def test_batched_upload_refuses_metadata_drift_with_the_same_etag(
    tmp_path: Path,
    archive: tuple[_FakeR2, Path],
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Confirm a listing mismatch with HEAD and preserve the live metadata."""
    client, site = archive
    old_etag = client.objects[KEEP]["ETag"]
    caplog.set_level(logging.INFO, logger="ormos.deploy")
    client.objects[KEEP]["CacheControl"] = "public, max-age=10"
    (site / KEEP).write_text("replacement", encoding="utf-8")
    monkeypatch.setattr("ormos.deploy.BATCH_READBACK_MIN_UPLOADS", 1)

    class Listing:
        def objects(self) -> Iterator[tuple[str, "R2ListedObject"]]:
            yield KEEP, cast("R2ListedObject", client.objects[KEEP])

    with pytest.raises(ValueError, match=f"deployment inventory: {KEEP}"):
        client.run(
            site,
            tmp_path / "plan",
            apply=True,
            listing=cast("R2ObjectListing", Listing()),
        )

    assert client.site_requests == [("HEAD", KEEP)]
    assert "Checking 1 of 1 existing objects with S3 HEAD" in caplog.text
    assert not (client.conditions or client.uploaded or client.deleted)
    assert client.objects[KEEP]["ETag"] == old_etag
    assert client.objects[KEEP]["CacheControl"] == "public, max-age=10"


def test_r2_delete_request_uses_content_md5(monkeypatch: pytest.MonkeyPatch) -> None:
    """Sign the marshalled delete batch with the checksum R2 accepts."""
    monkeypatch.setenv("ORMOS_R2_ACCOUNT_ID", "0" * 32)
    monkeypatch.setenv("ORMOS_R2_STATE_BUCKET", STATE_BUCKET)
    monkeypatch.setenv("ORMOS_R2_SITE_BUCKET", SITE_BUCKET)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test-key")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test-secret")
    client = _deployment().client
    requests: list[AWSPreparedRequest] = []

    def capture(request: AWSPreparedRequest, **_kwargs: object) -> None:
        requests.append(request)
        raise RuntimeError("Captured request before sending")

    client.meta.events.register("before-send.s3.DeleteObjects", capture)
    with pytest.raises(RuntimeError, match="Captured request before sending"):
        client.delete_objects(
            Bucket=SITE_BUCKET, Delete={"Objects": [{"Key": STALE}], "Quiet": True}
        )

    (request,) = requests
    assert isinstance(request.body, bytes)
    assert request.headers["Content-MD5"] == b64encode(
        md5(request.body, usedforsecurity=False).digest()
    )
    assert "x-amz-checksum-crc32" not in request.headers
