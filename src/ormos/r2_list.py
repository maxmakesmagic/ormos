"""Read object metadata in batches from the Cloudflare R2 REST API."""

import json
import re
from collections.abc import Generator
from contextlib import closing
from dataclasses import dataclass, field
from http.client import HTTPException, HTTPResponse, HTTPSConnection
from time import sleep
from typing import TypedDict
from urllib.parse import quote, urlencode

_ATTEMPTS = 4
_MAX_RETRY_DELAY = 15
_REQUEST_TIMEOUT = 20


class R2ListingError(Exception):
    """Report a listing failure without exposing credentials or response bodies."""


class R2ListedObject(TypedDict, total=False):
    """Represent the subset of S3 HEAD metadata present in a listing."""

    ETag: str
    ContentLength: int
    ContentType: str
    CacheControl: str
    Metadata: dict[str, str]


def diagnostic_id(value: object) -> str:
    """Limit service codes and request IDs to short, single-line identifiers."""
    if isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9._-]{1,128}", value):
        return value
    return "-"


def _field(data: dict, name: str) -> str:
    """Describe a listing field without disclosing object names or cursors."""
    if name not in data:
        return "missing"
    value = data[name]
    if value is None:
        return "null"
    if isinstance(value, (list, str)):
        return f"{type(value).__name__}[{len(value)}]"
    if isinstance(value, bool):
        return str(value)
    return type(value).__name__


def _read_page(response: HTTPResponse) -> tuple[list[object], str | None]:
    try:
        data = json.loads(response.read())
    except ValueError:
        raise R2ListingError("R2 object listing returned invalid JSON") from None
    if not isinstance(data, dict) or data.get("success") is not True:
        raise R2ListingError("R2 object listing reported an API error")
    objects = data.get("result")
    # R2 can omit result_info on the last page. Callers only trust returned
    # metadata and use HEAD for any keys they could not verify.
    if isinstance(objects, list) and "result_info" not in data:
        return objects, None
    info = data.get("result_info")
    if not isinstance(objects, list) or not isinstance(info, dict):
        raise R2ListingError(
            f"invalid listing fields (result={_field(data, 'result')}, "
            f"result_info={_field(data, 'result_info')})"
        )
    truncated = info.get("is_truncated")
    if truncated is False:
        return objects, None
    cursor = info.get("cursor")
    if (
        truncated is not True
        or not isinstance(cursor, str)
        or not cursor
        or not objects
    ):
        raise R2ListingError(
            f"invalid pagination data (rows={len(objects)}, "
            f"is_truncated={_field(info, 'is_truncated')}, cursor={_field(info, 'cursor')})"
        )
    return objects, cursor


def _read_object(row: object) -> tuple[str, R2ListedObject]:
    if not isinstance(row, dict):
        raise R2ListingError("R2 object listing returned an invalid object")
    key = row.get("key")
    size = row.get("size")
    etag = row.get("etag")
    if (
        not isinstance(key, str)
        or not key
        or type(size) is not int
        or size < 0
        or not isinstance(etag, str)
        or not etag
        or '"' in etag
    ):
        raise R2ListingError("R2 object listing returned invalid object identity")

    record: R2ListedObject = {"ContentLength": size, "ETag": f'"{etag}"'}
    http = row.get("http_metadata", {})
    custom = row.get("custom_metadata", {})
    if not isinstance(http, dict) or not isinstance(custom, dict):
        raise R2ListingError("R2 object listing returned invalid object metadata")
    content_type = http.get("contentType")
    cache_control = http.get("cacheControl")
    if isinstance(content_type, str):
        record["ContentType"] = content_type
    if isinstance(cache_control, str):
        record["CacheControl"] = cache_control
    if any(not isinstance(value, str) for value in custom.values()):
        raise R2ListingError("R2 object listing returned invalid custom metadata")
    record["Metadata"] = {name.lower(): value for name, value in custom.items()}
    return key, record


@dataclass(frozen=True, slots=True)
class R2ObjectListing:
    """List a bucket over one reusable HTTPS connection."""

    account: str
    bucket: str
    token: str = field(repr=False)

    def _page(
        self, connection: HTTPSConnection, path: str
    ) -> tuple[list[object], str | None]:
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/json",
        }
        for attempt in range(_ATTEMPTS):
            delay = 2**attempt
            try:
                connection.request("GET", path, headers=headers)
                with connection.getresponse() as response:
                    ray = diagnostic_id(response.getheader("CF-Ray"))
                    context = f"attempt={attempt + 1} cf-ray={ray}"
                    if response.status == 200:
                        try:
                            return _read_page(response)
                        except R2ListingError as error:
                            raise R2ListingError(
                                f"{context} HTTP 200: {error}"
                            ) from None
                    failure = f"{context} HTTP {response.status}"
                    if response.status not in (408, 429) and response.status < 500:
                        raise R2ListingError(failure)
                    retry_after = response.getheader("Retry-After")
                    if retry_after is not None and retry_after.isdecimal():
                        delay = max(delay, int(retry_after))
            except (OSError, HTTPException):
                failure = "R2 object listing failed to reach Cloudflare"
            except ValueError:
                raise R2ListingError(
                    "R2 object listing could not send a request"
                ) from None
            connection.close()
            if attempt == _ATTEMPTS - 1 or delay > _MAX_RETRY_DELAY:
                raise R2ListingError(failure)
            sleep(delay)
        raise AssertionError("R2 object listing exhausted its retry loop")

    def objects(
        self, *, per_page: int = 1_000, prefix: str = ""
    ) -> Generator[tuple[str, R2ListedObject], None, None]:
        """Yield key and metadata for objects under the requested prefix."""
        account = quote(self.account, safe="")
        bucket = quote(self.bucket, safe="")
        path = f"/client/v4/accounts/{account}/r2/buckets/{bucket}/objects"
        params = {"per_page": str(per_page)}
        if prefix:
            params["prefix"] = prefix
        previous_key = ""
        scanned = 0
        cursors: set[str] = set()
        with closing(
            HTTPSConnection("api.cloudflare.com", timeout=_REQUEST_TIMEOUT)
        ) as connection:
            while True:
                try:
                    rows, cursor = self._page(connection, f"{path}?{urlencode(params)}")
                    if cursor is not None and cursor in cursors:
                        raise R2ListingError(
                            "R2 object listing repeated a pagination cursor"
                        )
                    for row in rows:
                        key, record = _read_object(row)
                        if key <= previous_key:
                            raise R2ListingError(
                                "R2 object listing returned unordered keys"
                            )
                        previous_key = key
                        scanned += 1
                        yield key, record
                except R2ListingError as error:
                    raise R2ListingError(
                        f"page={len(cursors) + 1} per_page={per_page} scanned={scanned} {error}"
                    ) from None
                if cursor is None:
                    return
                cursors.add(cursor)
                params["cursor"] = cursor
