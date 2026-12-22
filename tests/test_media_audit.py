"""Exercise the media report against rendered pages and bucket listings."""

import csv
import json
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import pytest

from ormos.html import MEDIA_ORIGIN
from ormos.media_audit import write_report
from ormos.paths import write_new
from ormos.r2_list import R2ListingError, R2ObjectListing


def _site(root: Path) -> Path:
    site = root / "site"
    write_new(
        site / "index.html", '<a href="//MEDIA.ORMOS.UK/a%20b+1.pdf#page=2">PDF</a>'
    )
    write_new(site / "sitemap.xml", "<sitemapindex/>")
    write_new(root / "media-urls.jsonl", "")
    return site


def test_unlinked_media(tmp_path: Path) -> None:
    """Use rendered links, including players, and retain every known source."""
    site = _site(tmp_path)
    write_new(
        site / "sets" / "a" / "index.htm",
        f"""
        <audio src="{MEDIA_ORIGIN}/play.mp3"></audio>
        <a href="{MEDIA_ORIGIN}/download.m4a?download=1">Podcast</a>
        <section data-flash-player="{MEDIA_ORIGIN}/movie.swf?cors=1"></section>
        <video src="{MEDIA_ORIGIN}/clip.mp4">
          <track src="{MEDIA_ORIGIN}/clip.en-US.vtt" />
          <source src="http://media.ormos.uk/a&amp;b.webm">
        </video>
        <a href="https://i.ormos.uk/unused.zip">Other host</a>
        <a href="https://example.com/?go={MEDIA_ORIGIN}/unused.zip">Other link</a>
        <!-- <a href="{MEDIA_ORIGIN}/unused.zip">Comment</a> -->
        <p>{MEDIA_ORIGIN}/unused.zip</p>
        """,
    )
    write_new(site / "lookup.json", json.dumps([f"{MEDIA_ORIGIN}/unused.zip"]))
    (tmp_path / "media-urls.jsonl").write_text(
        "".join(
            json.dumps(
                {
                    "kind": "media",
                    "original_url": f"http://wizards.com/{name}.zip",
                    "target_url": f"{MEDIA_ORIGIN}/unused.zip",
                }
            )
            + "\n"
            for name in ("b", "a", "b")
        )
    )
    inventory = tmp_path / "media.json"
    keys = [
        "a b+1.pdf",
        "play.mp3",
        "download.m4a",
        "movie.swf",
        "clip.mp4",
        "clip.en-US.vtt",
        "a&b.webm",
        "Image.JPG",
        "robots.txt",
        "unused.zip",
        "No map.dec",
    ]
    inventory.write_text(
        json.dumps(
            [
                *({"Path": key, "Size": 20} for key in keys),
                {"Path": "picture", "Size": 7, "MimeType": "image/png"},
                {"Path": "directory", "IsDir": True, "Size": -1},
            ]
        )
    )
    output = StringIO()
    write_report(site, tmp_path, inventory, output)
    assert list(csv.reader(StringIO(output.getvalue()))) == [
        ["media_url", "extension", "bytes", "original_urls"],
        [f"{MEDIA_ORIGIN}/No%20map.dec", "dec", "20", ""],
        [
            f"{MEDIA_ORIGIN}/unused.zip",
            "zip",
            "20",
            "http://wizards.com/a.zip http://wizards.com/b.zip",
        ],
    ]


def test_live_inventory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the media bucket and fail before writing a report on partial listings."""
    site = _site(tmp_path)
    monkeypatch.setenv("ORMOS_R2_ACCOUNT_ID", "account")
    monkeypatch.setenv("ORMOS_R2_LIST_TOKEN", "token")
    output = StringIO()
    with patch.object(R2ObjectListing, "objects", autospec=True) as listing:
        listing.return_value = [
            ("a b+1.pdf", {"ContentLength": 12}),
            ("image", {"ContentLength": 11, "ContentType": "image/gif"}),
            ("new.txt", {"ContentLength": 4}),
        ]
        write_report(site, tmp_path, None, output)
        listing.assert_called_once_with(
            R2ObjectListing("account", "ormosmedia", "token")
        )
        assert output.getvalue().splitlines()[1:] == [f"{MEDIA_ORIGIN}/new.txt,txt,4,"]
        output = StringIO()
        listing.side_effect = R2ListingError("listing failed")
        with pytest.raises(R2ListingError):
            write_report(site, tmp_path, None, output)
        assert output.getvalue() == ""


def test_missing_site(tmp_path: Path) -> None:
    """Do not report the entire inventory when given a source checkout."""
    inventory = tmp_path / "media.json"
    inventory.write_text('[{"Path":"movie.swf","Size":123}]')
    with pytest.raises(ValueError, match="built Ormos site"):
        write_report(tmp_path, tmp_path, inventory, StringIO())


def test_unmapped_media(tmp_path: Path) -> None:
    """Count mapped targets, including derivatives, even without any page links."""
    inventory = tmp_path / "media.json"
    inventory.write_text(
        json.dumps(
            [
                {"Path": path, "Size": 4}
                for path in ("original.mp4", "copy.en.vtt", "other.mov")
            ]
        )
    )
    write_new(
        tmp_path / "media-urls.jsonl",
        json.dumps(
            {
                "original_url": f"{MEDIA_ORIGIN}/original.mp4",
                "target_url": f"{MEDIA_ORIGIN}/copy.en.vtt",
                "kind": "media",
                "role": "captions",
            }
        )
        + "\n"
        + json.dumps(
            {
                "original_url": "https://wizards.com/other.mov",
                "target_url": "https://media.wizards.com/other.mov",
                "kind": "media",
            }
        )
        + "\n",
    )
    output = StringIO()
    write_report(None, tmp_path, inventory, output)
    assert output.getvalue().splitlines()[1:] == [
        f"{MEDIA_ORIGIN}/original.mp4,mp4,4,",
        f"{MEDIA_ORIGIN}/other.mov,mov,4,",
    ]
