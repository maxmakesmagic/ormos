"""Exercise the read-only media index with local inventories and simulated HEADs."""

import base64
import csv
import hashlib
import json
import sys
from unittest.mock import MagicMock, call, patch

import pytest

from ormos import media_index, media_inventory, media_lookup
from ormos.media_inventory import MediaIndex
from ormos.media_lookup import Headers
from ormos.r2_list import R2ListingError, R2ObjectListing

_HOST = "https://media.wizards.com"
_SEALED = _HOST + "/2014/images/daily/li20141126_PTQ-Sealed-Deck.jpg"
_WALL = _HOST + "/images/magic/daily/wallpapers/wp_chandrasoutrage_"
_TAG = "c94e50c5b88f7400fb295df0a58670ca"
_CDX = "3KOFSASDHMF2H74TKOD5NFJDH3JFRI5H"
_EMPTY_CDX = "3I42H3S6NNFQ2MSVX7XZKYAYSCX5QBYJ"
_SIZE = 1437080
_WALL_TAG = f'"{_TAG}:1329064249"'
_REPLAY = "https://web.archive.org/web/20160101000000id_/"
_FILE = "https://i.ormos.uk/art%20file.jpg"


def _row(key, size=_SIZE, etag=_TAG, cdx=_CDX, **extra):
    return (
        json.dumps({"key": key, "size": size, "etag": etag, "cdx": cdx, **extra}) + "\n"
    )


@pytest.fixture
def directory(tmp_path, monkeypatch):
    """Keep the CLI fixtures and SQLite cache isolated from actual user data."""
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    folder = tmp_path / "index"
    folder.mkdir()
    (folder / "images.jsonl").write_text(_row("art file.jpg"))
    (folder / "media.jsonl").write_text(_row("file.pdf", 123, "f" * 32, "B" * 32))
    return folder


def _run(directory, *args):
    with patch.object(
        sys, "argv", ["ormos-media-index", "--index", str(directory), *map(str, args)]
    ):
        return media_index.main()


def _response(status, **headers):
    response = MagicMock()
    response.status = status
    response.__enter__.return_value = response
    response.getheader.side_effect = headers.get
    return response


def test_head_only_redirect_and_cache(directory, capsys):
    """Even a 303 must not turn a HEAD into a GET, including inside Wayback."""
    direct = _WALL + "1024x768.jpg?version=3"
    start = _REPLAY + direct.replace("https:", "http:") + "#image"
    redirect = _response(303, Location="/new path.jpg")
    reply = _response(200, ETag=_WALL_TAG, **{"Content-Length": str(_SIZE)})
    with patch("ormos.media_lookup.HTTPSConnection") as https:
        conn = https.return_value
        conn.getresponse.side_effect = [redirect, reply]
        assert _run(directory, "lookup", start) == 0
        assert _run(directory, "lookup", direct) == 0
        assert capsys.readouterr().out.splitlines() == [_FILE, _FILE]
        assert [c.args for c in conn.request.call_args_list] == [
            (
                "HEAD",
                "/images/magic/daily/wallpapers/wp_chandrasoutrage_1024x768.jpg?version=3",
            ),
            ("HEAD", "/new%20path.jpg"),
        ]
        assert all(c.args == ("media.wizards.com",) for c in https.call_args_list)
        reply.read.assert_not_called()
        redirect.read.assert_not_called()


@pytest.mark.parametrize(
    "address",
    [
        "https://example.org/",
        "https://user@media.wizards.com/f",
        "https://www.wizards.com:9900/file",
        "https://wizards.com.example.org/f",
    ],
)
def test_direct_and_redirected_hosts(address, directory):
    """Validate each destination before making a request."""
    with patch("ormos.media_lookup.HTTPSConnection") as https:
        with pytest.raises(SystemExit):
            _run(directory, "lookup", address)
        https.assert_not_called()
        https.return_value.getresponse.return_value = _response(302, Location=address)
        with pytest.raises(SystemExit):
            _run(directory, "lookup", _SEALED)
        assert https.call_count == 1


def test_same_bytes_multiple_urls(directory):
    """Discard only the NetStorage suffix. Keep every match across both hosts."""
    (directory / "media.jsonl").write_text(_row("a.jpg") + _row("b.png"))
    index = MediaIndex(directory)
    for tag in [
        _WALL_TAG,
        f'"{_TAG}:1329064255"',
        f'"{_TAG}:1591383933.670268"',
        f'"{_TAG}:1683207747.084"',
        f'"{_TAG.upper()}"',
    ]:
        assert Headers(200, str(_SIZE), tag).match(index) == (
            "match",
            [_FILE, "https://media.ormos.uk/a.jpg", "https://media.ormos.uk/b.png"],
        )
    assert Headers(200, "123", _WALL_TAG).match(index) == ("no_match", [])
    assert Headers(200, str(_SIZE), '"' + "1" * 32 + '"').match(index) == (
        "no_match",
        [],
    )


@pytest.mark.parametrize(
    ("headers", "expected"),
    [
        (Headers(404, "10"), "unavailable"),
        (Headers(410), "unavailable"),
        (Headers(503), "error"),
        (Headers(405), "inconclusive"),
        (Headers(200, "11"), "inconclusive"),
        (Headers(200, "", _WALL_TAG), "inconclusive"),
        (Headers(200, "0", _WALL_TAG), "inconclusive"),
        (Headers(200, "-1", _WALL_TAG), "inconclusive"),
        (Headers(200, str(_SIZE), f"W/{_WALL_TAG}"), "inconclusive"),
        (Headers(200, str(_SIZE), f'"{_TAG}-2"'), "inconclusive"),
        (Headers(200, str(_SIZE), f'"{_TAG}:foo"'), "inconclusive"),
        (Headers(200, str(_SIZE), f'"{_TAG}:123."'), "inconclusive"),
        (Headers(200, str(_SIZE), f'"{_TAG}:.123"'), "inconclusive"),
        (Headers(200, str(_SIZE), f'"{_TAG}:123x456"'), "inconclusive"),
    ],
)
def test_no_guessing(directory, headers, expected):
    """Never match by size alone or accept a weak or multipart tag as an MD5."""
    assert headers.match(MediaIndex(directory)) == (expected, [])


def test_multipart_object(directory):
    """An R2 multipart tag cannot rule out a copy of the right size."""
    (directory / "images.jsonl").write_text(_row("multipart.jpg", etag=_TAG + "-12"))
    assert Headers(200, str(_SIZE), _WALL_TAG).match(MediaIndex(directory)) == (
        "inconclusive",
        [],
    )


def test_cdx_lookup(directory, capsys):
    """Use the payload digest offline, even for objects with multipart ETags."""
    (directory / "images.jsonl").write_text(_row("art file.jpg", cdx=_CDX))
    (directory / "media.jsonl").write_text(
        _row("a.jpg", cdx="B" * 32, etag="b" * 32)
        + _row("b.jpg", etag=_TAG + "-2", cdx=_CDX)
    )
    with (
        patch("ormos.media_index.header_cache") as cache,
        patch("ormos.media_lookup.HTTPSConnection") as https,
    ):
        assert _run(directory, "lookup", "--cdx", _CDX) == 0
        assert capsys.readouterr().out.splitlines() == [
            _FILE,
            "https://media.ormos.uk/b.jpg",
        ]
        assert _run(directory, "lookup", "--cdx", "A" * 32) == 1
        assert "No indexed file" in capsys.readouterr().err
        with pytest.raises(SystemExit):
            _run(directory, "lookup", "--cdx", _TAG)
        with pytest.raises(SystemExit):
            _run(directory, "lookup", "--cdx", _CDX, "--refresh")
        cache.assert_not_called()
        https.assert_not_called()


def test_refresh_retains_cdx_only_for_unchanged_objects(directory):
    """A replacement file at the same key must lose its old digest."""
    images = directory / "images.jsonl"
    images.write_text("".join(_row(key, cdx=_CDX) for key in ("a", "b", "c", "d")))
    listing = [
        ("a", _SIZE, f'"{_TAG}"'),
        ("b", _SIZE + 1, _TAG),
        ("c", _SIZE, "e" * 32),
        ("new", _SIZE, _TAG),
    ]
    with (
        patch(
            "ormos.media_inventory._objects",
            side_effect=[listing, [("a", _SIZE, _TAG)]],
        ),
        patch("ormos.media_inventory._object_cdx", return_value="B" * 32) as read,
    ):
        assert _run(directory, "refresh") == 0
    assert [c.args[1] for c in read.call_args_list] == ["b", "c", "new", "a"]
    assert MediaIndex(directory).by_cdx(_CDX) == ["https://i.ormos.uk/a"]
    assert [
        json.loads(line).get("cdx") for line in images.read_text().splitlines()
    ] == [_CDX, "B" * 32, "B" * 32, "B" * 32]


@pytest.mark.parametrize("caption", [True, False])
def test_hash_new_ormos_object(directory, caption):
    """Hash the caption bytes using the caption checksum, not the video ID."""
    data = b"WEBVTT\n\nExample"
    digest = hashlib.sha256(data).hexdigest()
    identity = "f" * 64 if caption else digest
    suffix = f".en-US.{digest}.vtt" if caption else ".mp4"
    key = f"{identity[:2]}/{identity[2:4]}/{identity}{suffix}"
    tag = (
        _TAG + "-2" if caption else hashlib.md5(data, usedforsecurity=False).hexdigest()
    )
    response = _response(200)
    response.read.side_effect = [data[:3], data[3:], b""]
    with (
        patch(
            "ormos.media_inventory._objects",
            side_effect=[[("art file.jpg", _SIZE, _TAG)], [(key, len(data), tag)]],
        ),
        patch("ormos.media_inventory.HTTPSConnection") as https,
    ):
        https.return_value.getresponse.return_value = response
        assert _run(directory, "refresh") == 0
        assert https.call_args.args == ("media.ormos.uk",)
        assert https.return_value.request.call_args.args == ("GET", "/" + key)
    cdx = base64.b32encode(hashlib.sha1(data, usedforsecurity=False).digest()).decode(
        "ascii"
    )
    assert MediaIndex(directory).by_cdx(cdx) == [f"https://media.ormos.uk/{key}"]


@pytest.mark.parametrize(
    ("status", "body", "etag"),
    [
        (404, b"", _TAG),
        (302, b"", _TAG),
        (200, b"ab", _TAG),
        (200, b"abcd", _TAG),
        (200, b"xyz", _TAG + "-2"),
        (200, b"abc", _TAG),
    ],
)
def test_failed_object_read_keeps_inventories(directory, status, body, etag):
    """Reject redirects, truncated files, wrong checksums and stale ETags."""
    before = {p: p.read_bytes() for p in directory.iterdir()}
    key = "ba/78/" + hashlib.sha256(b"abc").hexdigest() + ".jpg"
    response = _response(status)
    response.read.side_effect = [body, b""]
    with (
        patch(
            "ormos.media_inventory._objects",
            side_effect=[[("art file.jpg", _SIZE, _TAG)], [(key, 3, etag)]],
        ),
        patch("ormos.media_inventory.HTTPSConnection") as https,
        pytest.raises(ValueError),
    ):
        https.return_value.getresponse.return_value = response
        media_inventory.refresh(directory)
    assert {p: p.read_bytes() for p in directory.iterdir()} == before


def test_check_mapped_targets_and_skip_empty_files(directory):
    """Check each public host and ignore the download query string."""
    (directory / "images.jsonl").write_text(
        _row("art file.jpg")
        + _row("empty.jpg", 0, "d41d8cd98f00b204e9800998ecf8427e", _EMPTY_CDX)
    )
    assert MediaIndex(directory).by_cdx(_EMPTY_CDX) == []
    report = directory.parent / "media-urls.jsonl"
    targets = [_FILE + "?download=1", "https://media.ormos.uk/file.pdf#page=2", _SEALED]
    report.write_text(
        "".join(json.dumps({"target_url": url}) + "\n" for url in targets)
    )
    assert _run(directory, "check", "--media-map", report) == 0
    for target in ("https://i.ormos.uk/file.pdf", "https://i.ormos.uk/empty.jpg"):
        report.write_text(json.dumps({"target_url": target}) + "\n")
        with pytest.raises(SystemExit):
            _run(directory, "check", "--media-map", report)


def test_user_cache_expiry_and_refresh(directory, monkeypatch, capsys):
    """Recompute matches from the latest inventory even with cached headers."""
    now = 100000
    monkeypatch.setattr(media_lookup.time, "time", lambda: now)
    with patch(
        "ormos.media_lookup._head", return_value=Headers(200, str(_SIZE), _WALL_TAG)
    ) as head:
        assert _run(directory, "lookup", _SEALED) == 0
        assert capsys.readouterr().out.strip() == _FILE
        (directory / "images.jsonl").write_text(_row("renamed.jpg"))
        now += 86399
        assert _run(directory, "lookup", _SEALED) == 0
        assert capsys.readouterr().out.strip().endswith("renamed.jpg")
        assert head.call_count == 1
        now += 1
        assert _run(directory, "lookup", _SEALED) == 0
        assert head.call_count == 2
        head.return_value = Headers(404)
        assert _run(directory, "lookup", _SEALED, "--refresh") == 1
        assert _run(directory, "lookup", _SEALED) == 1
        assert head.call_count == 4
    assert (directory.parent / "cache/ormos/media-index.sqlite3").is_file()
    assert sorted(p.name for p in directory.iterdir()) == [
        "images.jsonl",
        "media.jsonl",
    ]


def test_disposable_cache(directory, monkeypatch):
    """Fall back to HEAD if SQLite is unavailable, and respect the default home."""
    monkeypatch.delenv("XDG_CACHE_HOME")
    monkeypatch.setenv("HOME", str(directory.parent))
    db = directory.parent / ".cache/ormos/media-index.sqlite3"
    db.parent.mkdir(parents=True)
    db.write_bytes(b"unreadable cache")
    with patch(
        "ormos.media_lookup._head", return_value=Headers(200, str(_SIZE), _WALL_TAG)
    ) as head:
        assert _run(directory, "lookup", _SEALED) == 0
        db.unlink()
        assert _run(directory, "lookup", _SEALED) == 0
        assert head.call_count == 2
    assert db.is_file()


def test_resume_interrupted_batch(directory):
    """A new process can rebuild the output without probing completed URLs again."""
    first, second = _WALL + "1024x768.jpg", _WALL + "1280x960.jpg"
    source = directory.parent / "batch.txt"
    output = directory.parent / "results.csv"
    source.write_text(f"{first}\n\n{second}\n{_REPLAY + first}\n")
    args = ("lookup", "--input", source, "--output", output)
    ok = Headers(200, str(_SIZE), _WALL_TAG, "Tue, 22 Jun 2010 23:00:48 GMT")
    with patch(
        "ormos.media_lookup._head", side_effect=[ok, KeyboardInterrupt, ok]
    ) as head:
        with pytest.raises(KeyboardInterrupt):
            _run(directory, *args)
        assert _run(directory, *args) == 0
        assert head.call_args_list == [call(first), call(second), call(second)]
    with output.open() as stream:
        rows = list(csv.DictReader(stream))
    assert [row["ormos_url"] for row in rows] == [_FILE] * 3
    assert [row["original_url"] for row in rows] == [first, second, _REPLAY + first]
    assert all(row["last_modified"] == ok.modified for row in rows)
    assert all(row["checked_at"].endswith("+00:00") for row in rows)
    assert len({row["checked_at"] for row in rows}) == 1


def test_batch_input_error(directory):
    """Protect the input and previous results if the batch cannot start."""
    source = directory.parent / "input.csv"
    output = directory.parent / "output.csv"
    output.write_text("Previous results")
    source.write_text("bad_header\n")
    with pytest.raises(SystemExit):
        _run(directory, "lookup", "--input", source, "--output", output)
    assert output.read_text() == "Previous results"
    source.write_text("original_url\n" + _SEALED)
    with pytest.raises(SystemExit):
        _run(directory, "lookup", "--input", source, "--output", source)
    assert source.read_text() == "original_url\n" + _SEALED


def test_batch_rate_limit(directory, capsys):
    """Stop as soon as Wizards asks us to slow down."""
    source = directory.parent / "urls.txt"
    source.write_text(f"{_SEALED}\n{_HOST}/next.jpg\n")
    with patch("ormos.media_lookup._head", return_value=Headers(429)) as head:
        with pytest.raises(SystemExit):
            _run(directory, "lookup", "--input", source)
        head.assert_called_once_with(_SEALED)
    rows = list(csv.DictReader(capsys.readouterr().out.splitlines()))
    assert [row["http_status"] for row in rows] == ["429"]


def test_batch_errors(directory, capsys):
    """Continue after timeouts. Keep the input URL and a status for each result."""
    source = directory.parent / "input.csv"
    source.write_text(
        "original_url,notes\n" + _SEALED + ",a\n" + _HOST + "/b,b\n" + _HOST + "/c,c\n"
    )
    with patch(
        "ormos.media_lookup._head",
        side_effect=[TimeoutError("timed out"), Headers(404), Headers(200)],
    ):
        assert _run(directory, "lookup", "--input", source) == 1
    rows = list(csv.DictReader(capsys.readouterr().out.splitlines()))
    assert [row["result"] for row in rows] == ["error", "unavailable", "inconclusive"]
    assert rows[0]["error"] == "timed out"
    assert rows[1]["http_status"] == "404"


@pytest.mark.parametrize(
    "bad",
    [
        "",
        _row("a") + _row("a"),
        _row("z") + _row("a"),
        _row("x", size=True),
        _row("x", size=-1),
        _row("../x"),
        _row("bad", etag=""),
        _row("x", etag="nonsense"),
        json.dumps({"key": "x", "size": 1, "etag": _TAG}),
        json.dumps({"key": "x", "size": 1, "cdx": _CDX}),
        _row("x", sha1=_CDX),
        _row("x", cdx=None),
        _row("x", cdx=_CDX.lower()),
        _row("x", cdx="0" * 32),
        _row("x", cdx="A" * 31),
        _row("x", cdx="3I42H3S6NNFQ2MSVX7XZKYAYSCX5QBYJ"),
        _row("x", size=0, cdx=_CDX),
        "[]\n",
        '{"key":"incomplete"}\n',
    ],
)
def test_check_inventory(directory, bad):
    """Reject malformed, empty, unsorted or duplicate entries offline."""
    with patch.object(R2ObjectListing, "objects") as objects:
        assert _run(directory, "check") == 0
        (directory / "media.jsonl").write_text(bad)
        with pytest.raises(SystemExit):
            _run(directory, "check")
        objects.assert_not_called()


def test_refresh(directory, monkeypatch):
    """Both listings must succeed before the old files change."""
    monkeypatch.setenv("ORMOS_R2_ACCOUNT_ID", "d" * 32)
    monkeypatch.setenv("ORMOS_R2_LIST_TOKEN", "test-token")
    before = {p: p.read_bytes() for p in directory.iterdir()}
    obj = {"ETag": '"' + _TAG + '"', "ContentLength": _SIZE}
    images = [("a.jpg", obj), ("b.png", obj)]
    media = [("book.mobi", obj), ("robots.txt", obj)]
    with (
        patch.object(
            R2ObjectListing,
            "objects",
            autospec=True,
            side_effect=[images, R2ListingError("stopped")],
        ),
        patch("ormos.media_inventory._object_cdx", return_value=_CDX),
        pytest.raises(R2ListingError),
    ):
        media_inventory.refresh(directory)
    assert {p: p.read_bytes() for p in directory.iterdir()} == before
    with (
        patch.object(
            R2ObjectListing, "objects", autospec=True, side_effect=[images, media]
        ) as listing,
        patch("ormos.media_inventory._object_cdx", return_value=_CDX),
    ):
        assert _run(directory, "refresh") == 0
        assert [c.args[0].bucket for c in listing.call_args_list] == [
            "ormosimages",
            "ormosmedia",
        ]
    assert (directory / "media.jsonl").read_text() == json.dumps(
        {"key": "book.mobi", "size": _SIZE, "etag": _TAG, "cdx": _CDX},
        separators=(",", ":"),
    ) + "\n"
    assert len(MediaIndex(directory).matches[(_SIZE, _TAG)]) == 3
