"""Exercise the archive path checker with different directory layouts."""

from pathlib import Path

import pytest

from ormos.check_paths import check_paths


def write_page(content: Path, route: str, fields: str) -> Path:
    """Create a document where its header says it belongs."""
    path = content / (route.lstrip("/") + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nid: example\nlang: en\npath: {route}\n{fields}\n---\n", encoding="utf-8"
    )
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
        ("/fr/decks/test", "kind: deck"),
        ("/story/misplaced", "kind: story"),
        ("/story/planeswalkers/ajani", "kind: story\ncolumn_slug: uncategorised"),
        ("/story/planes/alara/revision", "kind: story"),
        ("/story/unknown/karn", "kind: story"),
    ],
)
def test_inconsistent_metadata(tmp_path: Path, route: str, fields: str) -> None:
    """Reject incorrect directories even if the URL matches the file."""
    write_page(tmp_path, route, fields)
    assert check_paths(tmp_path) == 1


def test_report_all_bad_paths(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Report a misplaced file and a broken header in the same run."""
    original = write_page(tmp_path, "/en/decks/list-example", "kind: deck")
    misplaced = original.rename(tmp_path / "misplaced.md")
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
