"""Exercise the canonical search plan and the filters for archive pages."""

import json
from pathlib import Path

import pytest

from ormos.content import Document
from ormos.search import validate_search_plan


@pytest.mark.parametrize(
    ("shards", "error"),
    [
        ([{"name": "part-001", "paths": ["/a", "/b"]}], None),
        ([{"name": "part-001", "paths": ["/a"]}], "missing 1 canonical"),
        ([{"name": "part-001", "paths": ["/a", "/old"]}], "Unexpected or repeated"),
        ([{"name": "part-001", "paths": ["/a", "/a", "/b"]}], "Unexpected or repeated"),
        ([{"name": "part-001", "paths": []}], "has no members"),
        ([{"name": "part-1", "paths": ["/a", "/b"]}], "Invalid search shard name"),
        (
            [
                {"name": "part-002", "paths": ["/a"]},
                {"name": "part-001", "paths": ["/b"]},
            ],
            "Unordered search shard name",
        ),
    ],
)
def test_search_plan(tmp_path: Path, shards: list[dict], error: str | None) -> None:
    """Keep a place for every page, even when it is excluded from search."""
    documents = [
        Document.read({"id": "a", "kind": "article", "path": "/a"}),
        Document.read(
            {
                "id": "b",
                "kind": "article",
                "path": "/b",
                "search_exclusion": "Missing card pool.",
            }
        ),
    ]
    path = tmp_path / "search-plan.json"
    path.write_text(json.dumps({"version": 1, "shards": shards}), encoding="utf-8")
    if error:
        with pytest.raises(ValueError, match=error):
            validate_search_plan(documents, path)
    else:
        validate_search_plan(reversed(documents), path)


def test_search_plan_version(tmp_path: Path) -> None:
    """Reject an unknown plan format even when there are no documents."""
    path = tmp_path / "search-plan.json"
    path.write_text('{"version": 2, "shards": []}', encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported search plan"):
        validate_search_plan([], path)


@pytest.mark.parametrize("reason", [None, True, False, "  "])
def test_search_exclusion_requires_a_reason(reason: object) -> None:
    """Reject empty reasons and YAML flags."""
    with pytest.raises(ValueError, match="search exclusion reason for mox"):
        Document.read(
            {
                "id": "mox",
                "kind": "article",
                "path": "/en/articles/mox",
                "search_exclusion": reason,
            }
        )


def test_document_search_filters() -> None:
    """Index filters for articles and events, and keep title search article-only."""
    article = Document.read(
        {
            "id": "lotus",
            "kind": "article",
            "path": "/en/articles/lotus",
            "title": "Black Lotus",
            "published": "2004-02-03",
            "authors": [
                {"slug": "alice", "name": "Alice Example"},
                {"slug": "bob", "name": "Bob Example"},
            ],
            "column_slug": "feature",
            "column": "Feature",
        }
    )
    undated = Document.read(
        {
            "id": "mox",
            "kind": "article",
            "path": "/en/articles/mox",
            "title": "Mox Sapphire",
            "published": "1969-12-31",
        }
    )
    event = Document.read(
        {
            "id": "finals",
            "kind": "event",
            "path": "/en/events/finals",
            "title": "Finals",
            "published": "2006-10-08",
        }
    )
    assert article.in_title_search and undated.in_title_search
    assert not event.in_title_search
    assert article.search_filters == {
        "author": {"alice": "Alice Example", "bob": "Bob Example"},
        "column": {"feature": "Feature"},
        "year": {"2004": "2004"},
    }
    assert undated.search_filters["year"] == {"undated": "Undated"}
    assert event.search_filters["year"] == {"2006": "2006"}
