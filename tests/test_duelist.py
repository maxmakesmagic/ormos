"""Browse The Duelist through its contents, columns and author pages."""

import json
from hashlib import sha1
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.check_paths import expected_path
from ormos.content import ArticleSource, Document
from ormos.duelist import Duelist
from ormos.paths import site_file, write_new
from ormos.search import SearchIndex

ORIGIN = "http://www.wizards.com/Duelist_Online"
ARTICLE = "/en/articles/duelist-features/1994/01-circles-of-protection"


def _page(source: Path, slug: str, url: str, date: str = "") -> None:
    write_new(
        source / "sites/the-duelist" / f"{slug}.md",
        f"""---
date: {date}
source:
  url: {ORIGIN}/{url}
  wayback_url: https://web.archive.org/web/19990101000000id_/{ORIGIN}/{url}
---
The original contents.
""",
    )


def test_back_issues(tmp_path: Path) -> None:
    """Use the same article on every listing and keep the year without a day."""
    source = tmp_path / "source"
    data = tmp_path / "data"
    output = tmp_path / "output"
    data.mkdir()
    _page(source, "index", "DOL_Back_Issues.html")
    _page(source, "issue-1", "Issue_1/Welcome.html", "Winter 1994")
    _page(source, "issue-2", "Issue_2/Welcome.html", "Summer 1994")
    content = source / "content"
    article = content / f"{ARTICLE[1:]}.md"
    write_new(
        article,
        f"""---
id: circles
kind: article
path: {ARTICLE}
title: Circles of Protection
published: '1994'
duelist_issue: 1
duelist_page: 18
encyclopedia_slug: circles-of-protection
column_slug: duelist-features
column: 'The Duelist: Features'
authors:
- slug: chris-page
  name: Chris Page
source:
  url: {ORIGIN}/Issue_1/1-CoP.html
source_aliases:
- http://www.wizards.com/duelist/columns/1-CoP.asp
---
[Contents]({ORIGIN}/Issue_1/Welcome.html)
""",
    )
    record = ArticleSource.read(article)
    assert expected_path(record) == article.relative_to(content)
    assert record.document.day is None
    assert SearchIndex.document_filters(record.document)["year"] == {"1994": "1994"}
    report = "/en/articles/duelist-features/1994/01-report"
    write_new(
        content / f"{report[1:]}.md",
        f"""---
id: report
kind: article
path: {report}
title: A tournament report
published: '1994'
duelist_issue: 1
duelist_online: true
column_slug: duelist-features
column: 'The Duelist: Features'
source:
  url: {ORIGIN}/Issue_1/Report.html
---
Tournament coverage.
""",
    )
    ArchiveBuilder(source, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text(encoding="utf-8")

    assert 'href="/the-duelist"' in page("/minisites")
    hub = page("/the-duelist")
    assert 'href="/minisites" aria-current="location"' in hub
    assert 'href="/columns/duelist-features"' in hub
    assert 'href="/the-duelist/issue-1"' in hub
    assert "Winter 1994" in hub
    first = page("/the-duelist/issue-1")
    assert 'rel="next" href="/the-duelist/issue-2"' in first
    assert 'rel="prev"' not in first
    assert "The original contents." in first
    assert "p. 18" in first
    assert 'href="/en/authors/chris-page"' in first
    magazine, online = first.split('<h2 id="online">Online features</h2>')
    assert ARTICLE in magazine and report not in magazine
    assert report in online and ARTICLE not in online
    assert 'href="/the-duelist/issue-1#online"' in page(report)
    assert 'href="/the-duelist/issue-1#online"' in page("/columns/duelist-features")
    assert "The Duelist Online" in page(report)
    second = page("/the-duelist/issue-2")
    assert 'rel="prev" href="/the-duelist/issue-1"' in second
    assert 'rel="next"' not in second
    assert "The original contents." in second
    assert "Magic articles" not in second
    assert "Online features" not in second
    for path in (
        "/the-duelist/issue-1",
        "/columns/duelist-features",
        "/en/articles/duelist-features",
        "/authors/chris-page",
        "/years/1994",
    ):
        assert f'href="{ARTICLE}"' in page(path)
    text = page(ARTICLE)
    assert 'href="https://encyclopedia.ormos.uk/library/circles-of-protection/"' in text
    assert "encyclopedia.ormos.uk" not in page(report)
    assert 'href="/the-duelist/issue-1">Contents</a>' in text
    assert 'href="/the-duelist/issue-1">Issue 1</a>' in text
    assert "article:published_time" not in text
    assert "1994-01-01" not in text
    for url, target in (
        (f"{ORIGIN}/DOL_Back_Issues.html", "/the-duelist"),
        (f"{ORIGIN}/Issue_1/Welcome.html", "/the-duelist/issue-1"),
        ("http://www.wizards.com/duelist/columns/1-CoP.asp", "/id/circles"),
    ):
        key = sha1(url.encode(), usedforsecurity=False).hexdigest()
        bucket = output / "assets/url-lookup" / f"{key[:2]}.json"
        assert json.loads(bucket.read_bytes())[key[2:]] == target


def test_missing_issue(tmp_path: Path) -> None:
    """Keep links to adjacent issues in numerical order."""
    _page(tmp_path, "index", "DOL_Back_Issues.html")
    _page(tmp_path, "issue-2", "Issue_2/Welcome.html", "Summer 1994")
    with pytest.raises(ValueError, match="Missing Duelist issue 1"):
        Duelist.read(tmp_path)


def test_year_without_issue() -> None:
    """Preserve normal date handling outside the magazine."""
    doc = Document.read(
        {"id": "example", "path": "/example", "kind": "article", "published": "1994"}
    )
    assert doc.year is None
    assert SearchIndex.document_filters(doc)["year"] == {"undated": "Undated"}


@pytest.mark.parametrize(
    "fields",
    [
        {"duelist_online": True},
        {"duelist_online": "false", "duelist_issue": 1},
        {"duelist_online": True, "duelist_issue": 1, "duelist_page": 18},
    ],
)
def test_online_feature_metadata(fields: dict) -> None:
    """Online features belong to an issue and have no printed page number."""
    with pytest.raises(ValueError, match="Invalid Duelist"):
        Document.read({"id": "report", "path": ARTICLE, "kind": "article", **fields})
