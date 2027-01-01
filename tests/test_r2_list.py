"""Test object metadata listings and fallback errors."""

import json
import os
from contextlib import closing
from unittest.mock import MagicMock

import pytest

from ormos import r2_list


def test_lists_archive_with_repo_token() -> None:
    """Check live R2 list access when CI supplies a token."""
    token = os.environ.get("ORMOS_R2_LIST_TOKEN")
    if not token:
        pytest.skip("ORMOS_R2_LIST_TOKEN is unavailable")
    listing = r2_list.R2ObjectListing(
        os.environ["ORMOS_R2_ACCOUNT_ID"],
        os.environ.get("ORMOS_R2_SITE_BUCKET") or "ormos-site",
        token,
    )

    with closing(listing.objects(per_page=1)) as objects:
        assert next(objects, None) is not None


def _response(status, data=None, retry_after=None, ray=None):
    response = MagicMock()
    response.__enter__.return_value = response
    response.status = status
    response.getheader.side_effect = {"Retry-After": retry_after, "CF-Ray": ray}.get
    response.read.return_value = json.dumps(data).encode()
    return response


def _listing(monkeypatch, *responses):
    connection = MagicMock()
    connection.getresponse.side_effect = responses
    monkeypatch.setattr(r2_list, "HTTPSConnection", lambda *args, **kwargs: connection)
    return connection, r2_list.R2ObjectListing("account", "bucket", "private-token")


def _page(key, *, truncated, cursor=None):
    return _response(
        200,
        {
            "success": True,
            "result": [
                {
                    "key": key,
                    "size": 125,
                    "etag": "e7a8",
                    "http_metadata": {
                        "contentType": "text/html",
                        "cacheControl": "max-age=60",
                    },
                    "custom_metadata": {
                        "SHA256": "digest",
                        "redirectlocation": "/destination",
                    },
                }
            ],
            "result_info": {"is_truncated": truncated, "cursor": cursor},
        },
    )


def test_lists_and_normalizes_metadata(monkeypatch):
    """Request every page and match the field names used by S3 HEAD."""
    connection, listing = _listing(
        monkeypatch,
        _page("a", truncated=True, cursor="x+/="),
        _page("b", truncated=False),
    )

    metadata = {
        "ETag": '"e7a8"',
        "ContentLength": 125,
        "ContentType": "text/html",
        "CacheControl": "max-age=60",
        "Metadata": {"sha256": "digest", "redirectlocation": "/destination"},
    }
    assert list(listing.objects()) == [("a", metadata), ("b", metadata)]
    first, second = connection.request.call_args_list
    assert first.args == (
        "GET",
        "/client/v4/accounts/account/r2/buckets/bucket/objects?per_page=1000",
    )
    assert first.kwargs["headers"]["Authorization"] == "Bearer private-token"
    assert second.args[1].endswith("&cursor=x%2B%2F%3D")
    assert "private-token" not in repr(listing)
    connection.close.assert_called_once()


def test_lists_a_prefix_through_a_final_page_without_result_info(monkeypatch):
    """Use valid metadata even when R2 omits pagination on the last page."""
    connection, listing = _listing(
        monkeypatch,
        _page("a +/one", truncated=True, cursor="next"),
        _response(
            200,
            {
                "success": True,
                "result": [{"key": "a +/two", "size": 12, "etag": "abc"}],
            },
        ),
    )
    assert [key for key, _ in listing.objects(prefix="a +/")] == ["a +/one", "a +/two"]
    first, last = connection.request.call_args_list
    assert first.args[1].endswith("?per_page=1000&prefix=a+%2B%2F")
    assert last.args[1] == first.args[1] + "&cursor=next"


def test_empty_listing_without_result_info(monkeypatch):
    """R2 also omits pagination when there are no objects under the prefix."""
    _, listing = _listing(monkeypatch, _response(200, {"success": True, "result": []}))
    assert list(listing.objects(prefix="absent/")) == []


def test_retries_rate_limit_and_network_failure(monkeypatch):
    """Use Retry-After and reconnect before another attempt."""
    delay = MagicMock()
    monkeypatch.setattr(r2_list, "sleep", delay)
    connection, listing = _listing(
        monkeypatch,
        _response(429, retry_after="4"),
        ConnectionError("private-token"),
        _page("a", truncated=False),
    )

    assert len(list(listing.objects())) == 1
    assert [call.args[0] for call in delay.call_args_list] == [4, 2]
    assert connection.request.call_count == 3
    assert connection.close.call_count == 3


@pytest.mark.parametrize("status,retry_after", [(403, None), (429, "300")])
def test_fails_without_retrying_permission_or_long_rate_limit(
    monkeypatch, status, retry_after
):
    """Return a sanitized error so the caller can fall back to S3."""
    connection, listing = _listing(
        monkeypatch, _response(status, {"detail": "private-token"}, retry_after)
    )

    with pytest.raises(r2_list.R2ListingError, match=f"HTTP {status}$"):
        list(listing.objects())
    connection.request.assert_called_once()


@pytest.mark.parametrize(
    "second_cursor,error",
    [(None, "invalid pagination"), ("same-cursor", "repeated a pagination cursor")],
)
def test_rejects_incomplete_pagination(monkeypatch, second_cursor, error):
    """Fail closed when Cloudflare cannot identify the next page."""
    _, listing = _listing(
        monkeypatch,
        _page("a", truncated=True, cursor="same-cursor"),
        _page("b", truncated=True, cursor=second_cursor),
    )

    with pytest.raises(r2_list.R2ListingError, match=error):
        list(listing.objects())


@pytest.mark.parametrize(
    "fields,detail",
    [
        (
            {"result": [{"key": "private-key"}], "result_info": None},
            "result=list[1], result_info=null",
        ),
        ({"result": None, "result_info": {}}, "result=null, result_info=dict"),
        (
            {"result": [], "result_info": {"cursor": "private-cursor"}},
            "rows=0, is_truncated=missing, cursor=str[14]",
        ),
    ],
)
def test_listing_error_describes_the_failed_page(monkeypatch, fields, detail):
    """Identify the page and malformed fields without exposing the payload."""
    connection, listing = _listing(
        monkeypatch,
        _page("private-key", truncated=True, cursor="private-cursor"),
        _response(200, {"success": True, **fields}, ray="1234abcd-LHR"),
    )

    with pytest.raises(r2_list.R2ListingError) as failure:
        list(listing.objects(per_page=10))
    message = str(failure.value)
    assert "page=2 per_page=10 scanned=1" in message
    assert "attempt=1 cf-ray=1234abcd-LHR HTTP 200" in message
    assert detail in message
    assert "private-" not in message
    assert connection.request.call_count == 2
