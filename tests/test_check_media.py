"""Check the archive's missing media list against real Markdown links."""

import csv
import json
from pathlib import Path

import pytest

from ormos.check_paths import check_paths
from ormos.paths import write_new

_RULES = "http://www.wizards.com/dci/downloads/rules.pdf"
_MATCH = "http://webcast.wizards.com/events/match.zip"
_RADIO = "http://webcast.wizards.com/radio.mp3"
_REPLAY = "https://web.archive.org/web/20050102030405id_/"
_TARGET = "https://media.ormos.uk/a/b/c.pdf"


def _article(root: Path, body: str) -> Path:
    path = root / "content/en/articles/feature/undated/example.md"
    write_new(
        path,
        "---\nid: example\nlang: en\nkind: article\ncolumn_slug: feature\n"
        "path: /en/articles/feature/undated/example\n"
        f"title: Example\nsource:\n  url: {_MATCH}\n---\n{body}\n",
    )
    return path


def _missing(root: Path, *urls: str) -> None:
    write_new(
        root / "data/missing-media.jsonl",
        "".join(json.dumps({"url": url}) + "\n" for url in urls),
    )


def test_recovered_and_unused_urls(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A media alias, a podcast and an unused warning each need a correction."""
    _article(
        tmp_path,
        f"[Rules]({_RULES}) [Podcast]({_RADIO})\n\n"
        f"![image]({_MATCH})\n\n`[sample]({_MATCH})`\n\n<!-- [old]({_MATCH}) -->",
    )
    _missing(tmp_path, _RULES, _RADIO, _MATCH)
    write_new(
        tmp_path / "data/media-urls.jsonl",
        json.dumps(
            {
                "kind": "media",
                "original_url": _RULES.replace("http://www.", "https://"),
                "target_url": _TARGET,
            }
        ),
    )
    podcast = {"url": _TARGET[:-3] + "mp3", "original_urls": [_RADIO]}
    write_new(tmp_path / "data/podcasts.json", json.dumps({"podcasts": [podcast]}))

    assert check_paths(tmp_path / "content", media_report=tmp_path / "review.csv") == 1
    errors = capsys.readouterr().err
    assert f"already recovered: {_RULES}" in errors
    assert f"already recovered: {_RADIO}" in errors
    assert f"no Markdown link uses {_MATCH}" in errors


def test_downloads_across_the_archive(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Inspect raw HTML, Markdown references, minisites and links in set menus."""
    source = _article(
        tmp_path,
        f"[Match][link]\n\n[link]: {_REPLAY}{_MATCH}%20#start\n\n"
        f'<a title="Rules" href="{_RULES}?a=1&amp;b=2#page=3">Rules</a>\n\n'
        "[Other](https://example.org/rules.pdf)",
    )
    _missing(tmp_path, _MATCH)
    write_new(tmp_path / "sites/event.md", f"# Event\n\n[Podcast]({_RADIO})")
    write_new(
        tmp_path / "sets/test/index.md",
        f"---\nlayout:\n  areas:\n    - href: {_RULES}\n---\n"
        f"[Download]({_REPLAY}https://mi.wizards.com/clip.MP4)",
    )

    assert check_paths(tmp_path / "content", media_report=tmp_path / "review.csv") == 1
    errors = capsys.readouterr().err
    assert f"{source}: unreviewed media link: {_RULES}?a=1&b=2" in errors
    assert f"sites/event.md: unreviewed media link: {_RADIO}" in errors
    assert f"sets/test/index.md: unreviewed media link: {_RULES}" in errors
    assert (
        "sets/test/index.md: unreviewed media link: https://mi.wizards.com/clip.MP4"
        in errors
    )
    assert errors.count("unreviewed media link") == 4
    assert _MATCH not in errors


def test_reviewed_downloads_and_other_formats(tmp_path: Path) -> None:
    """Keep reviewed external links and list unreviewed documents separately."""
    word = "https://www.wizards.com/notes.docx"
    source = _article(
        tmp_path,
        f"[Rules]({_RULES}#page=4) [Notes]({_REPLAY}{word}) [Notes again]({word})",
    )
    _missing(tmp_path, _RADIO)
    write_new(tmp_path / "sites/archive.md", f"# Archive\n\n[Show]({_REPLAY}{_RADIO})")
    write_new(
        tmp_path / "data/media-urls.jsonl",
        json.dumps(
            {"kind": "media", "original_url": _RULES, "target_url": _REPLAY + _RULES}
        ),
    )
    report = tmp_path / "review.csv"
    assert check_paths(tmp_path / "content", media_report=report) == 0
    with report.open(encoding="utf-8") as stream:
        assert list(csv.DictReader(stream)) == [
            {
                "original_url": word,
                "example_link": _REPLAY + word,
                "example_source": str(source),
            }
        ]


def test_media_server_links(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Require a decision for each linked file, even without a file extension."""
    host = "https://media.wizards.com"
    _article(
        tmp_path,
        f"[Wallpaper]({host}/wall.JPG) [Book]({_REPLAY}{host}/book.mobi#start)\n\n"
        f"[Cover]({host}/cover) [Notes]({host}/release.docx)\n\n"
        f"[Article]({host}/legacy/article.aspx?x=mtg/daily/example)\n\n"
        f"[Archive]({_REPLAY}{host}/legacy/archive.aspx?author=example)\n\n"
        f"[Index]({host}/legacy/) ![Thumbnail]({host}/thumb.png)\n\n"
        "[Art](https://media.magic.wizards.com/art.jpg)",
    )
    assert check_paths(tmp_path / "content", media_report=tmp_path / "review.csv") == 1
    errors = capsys.readouterr().err
    for name in ("wall.JPG", "book.mobi", "cover", "release.docx"):
        assert f"unreviewed media link: {host}/{name}\n" in errors
    assert errors.count("unreviewed media link") == 4


def test_media_server_images(tmp_path: Path) -> None:
    """Count a linked image on its own page and accept a mapped wallpaper."""
    wall = "http://media.wizards.com/desktop.jpg"
    phone = "http://media.wizards.com/phone.jpg"
    _article(tmp_path, f"[Phone]({_REPLAY}{phone})")
    _missing(tmp_path, phone)
    write_new(tmp_path / "sites/desktop.md", f"# Desktop\n\n[Wallpaper]({wall})")
    write_new(
        tmp_path / "data/media-urls.jsonl",
        json.dumps(
            {
                "kind": "image",
                "download": True,
                "original_url": wall,
                "target_url": "https://i.ormos.uk/a/b/c.jpg",
            }
        ),
    )
    assert check_paths(tmp_path / "content", media_report=tmp_path / "review.csv") == 0


def test_duplicate_warnings(tmp_path: Path) -> None:
    """Two fragments of the same file cannot have separate warnings."""
    _article(tmp_path, f"[Rules]({_RULES})")
    _missing(tmp_path, _RULES, _RULES + "#page=2")
    with pytest.raises(ValueError, match="Duplicate missing media address"):
        check_paths(tmp_path / "content", media_report=tmp_path / "review.csv")


def test_unreviewed_encoded_extension(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A link can encode the dot in a filename."""
    url = "https://www.wizards.com/decks/archive%2Ezip"
    _article(tmp_path, f"[Decks]({url})")
    assert check_paths(tmp_path / "content", media_report=tmp_path / "review.csv") == 1
    assert url in capsys.readouterr().err
