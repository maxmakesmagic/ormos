"""Exercise the archive path checker with different directory layouts."""

import json
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.check_paths import check_paths
from ormos.content import ArticleSource
from ormos.paths import write_new
from ormos.search import PAGEFIND_VERSION


def write_page(content: Path, route: str, fields: str) -> Path:
    """Write the fixture at its public path."""
    path = content / (route.lstrip("/") + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nid: example\nlang: en\n{fields}\n---\n", encoding="utf-8")
    return path


def test_archive_layouts(tmp_path: Path) -> None:
    """Accept undated articles, both forms of coverage and decks."""
    write_page(
        tmp_path,
        "/en/articles/feature/undated/example",
        "kind: article\ncolumn_slug: feature",
    )
    write_page(
        tmp_path,
        "/en/articles/event-coverage/2004/round-one",
        "kind: event\ncolumn_slug: event-coverage\npublished: 2004-05-01",
    )
    write_page(
        tmp_path,
        "/en/events/2014/minneapolis14-2/recap",
        "kind: event\nevent_code: minneapolis14_2\npublished: 2015-01-01",
    )
    write_page(tmp_path, "/en/decks/list-example", "kind: deck")
    assert check_paths(tmp_path) == 0


def test_path_comes_from_filename(tmp_path: Path) -> None:
    """Preserve dots in filenames and paths that point to other documents."""
    content = tmp_path / "content" / "another-root"
    url = "/en/articles/feature/2014/part.1"
    source = write_page(
        content,
        url,
        "kind: article\ncolumn_slug: feature\npublished: 2014-05-01\n"
        "reprint_of:\n  path: /original\n  published: 2010-01-01\n"
        "associated_pages:\n  - path: /related\n    label: Related",
    )
    document = ArticleSource.read(source, content).document
    assert document.path == url
    assert document.reprint_of and document.reprint_of.path == "/original"
    assert document.associated_pages[0].path == "/related"


def test_reject_obsolete_header_path(tmp_path: Path) -> None:
    """A file cannot override its route with a header."""
    source = write_page(tmp_path, "/en/decks/example", "kind: deck\npath: /old")
    with pytest.raises(ValueError, match="top-level path"):
        ArticleSource.read(source, tmp_path)


@pytest.mark.parametrize(
    ("reference", "error"),
    [
        ("search-plan.json", "Unexpected or repeated search path"),
        ("redirects.jsonl", "needs a canonical destination"),
    ],
)
def test_rename_with_stale_reference(
    tmp_path: Path, reference: str, error: str
) -> None:
    """A valid filename change still fails if an old reference remains."""
    source = tmp_path / "source"
    data = source / "data"
    old = "/en/decks/original"
    page = write_page(source / "content", old, "kind: deck")
    page.rename(page.with_name("renamed.md"))
    if reference == "search-plan.json":
        record = {
            "version": 1,
            "pagefind_version": PAGEFIND_VERSION,
            "shards": [{"name": "part-001", "paths": [old]}],
        }
    else:
        record = {"path": "/previous", "target": old}
    write_new(data / reference, json.dumps(record))
    with pytest.raises(ValueError, match=error):
        ArchiveBuilder(source, data, tmp_path / "output", 1).build()


@pytest.mark.parametrize(
    ("route", "fields"),
    [
        (
            "/en/articles/feature/2014/test",
            "kind: article\ncolumn_slug: wallpapers\npublished: 2014-05-01",
        ),
        (
            "/en/articles/wallpapers/2013/test",
            "kind: article\ncolumn_slug: wallpapers\npublished: 2014-05-01",
        ),
        ("/en/articles/feature/undated/test", "kind: article"),
        ("/en/events/2014/other/recap", "kind: event\nevent_code: finals"),
        ("/en/events/14/finals/recap", "kind: event\nevent_code: finals"),
        ("/en/articles/test/2014/recap", "kind: deck"),
        ("/fr/decks/test", "kind: deck"),
        ("/en/decks/unsafe name", "kind: deck"),
        ("/story/misplaced", "kind: story"),
        ("/story/planeswalkers/ajani", "kind: story\ncolumn_slug: uncategorised"),
        ("/story/planes/alara/revision", "kind: story"),
        ("/story/unknown/karn", "kind: story"),
    ],
)
def test_inconsistent_metadata(tmp_path: Path, route: str, fields: str) -> None:
    """Reject directories that disagree with the document metadata."""
    write_page(tmp_path, route, fields)
    assert check_paths(tmp_path) == 1


def test_report_all_bad_paths(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Report a misplaced file and a broken header in the same run."""
    original = write_page(tmp_path, "/en/decks/list-example", "kind: deck")
    misplaced = original.rename(tmp_path / "list-example.md")
    bad = tmp_path / "bad.md"
    bad.write_text("No header\n", encoding="utf-8")
    assert check_paths(tmp_path) == 1
    errors = capsys.readouterr().err
    assert str(original) in errors
    assert str(misplaced) in errors
    assert str(bad) in errors


def test_empty_checkout(tmp_path: Path) -> None:
    """A checkout without archive files cannot establish that paths are correct."""
    assert check_paths(tmp_path) == 1
