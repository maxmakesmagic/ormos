"""Check the generated archive navigation."""

import json
import re
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest

from ormos.content import ArticleSource, Document, Person
from ormos.media_search import MediaSearchRecord
from ormos.paths import site_file, write_new
from ormos.profiles import AuthorProfile
from ormos.site import Site
from ormos.videos import VideoLibrary


def _document(slug: str, published: str, kind: str = "article") -> Document:
    directory = "articles" if kind == "article" else "events"
    return Document.read(
        {
            "id": slug,
            "kind": kind,
            "path": f"/en/{directory}/{slug}",
            "published": published,
        }
    )


def _write_navigation(
    output: Path,
    documents: list[Document],
    *,
    event_names: dict[str, str] | None = None,
) -> Site:
    site = Site(output, event_names)
    for document in documents:
        write_new(
            site_file(output, document.path), ArticleSource(document, "").render()
        )
        site.add_document(document)
    site.navigation(VideoLibrary((), {}))
    site.search_navigation()
    return site


def _pagination(page: str) -> str:
    start = page.index('<nav class="pagination"')
    return page[start : page.index("</nav>", start)]


def _directory_pages(site: Site, path: str) -> list[str]:
    """Follow the navigation and make sure it reaches every numbered page once."""
    remaining = {url for url in site.paths if url.startswith(f"{path}/page/")}
    assert remaining
    pages = [site_file(site.output, path).read_text()]
    while link := re.search(r'href="([^"]+)" rel="next"', pages[-1]):
        assert link[1] == f"{path}/page/{len(pages) + 1}"
        remaining.remove(link[1])
        pages.append(site_file(site.output, link[1]).read_text())
    assert not remaining
    assert all(page.count('<nav class="pagination"') == 2 for page in pages)
    return pages


def test_random_article_prefixes(tmp_path: Path) -> None:
    """Group eligible article IDs by their first character."""
    branch = _document("branch", "2004-02-05")
    intro = Document.read(
        {
            "id": "intro",
            "kind": "article",
            "path": "/en/articles/intro",
            "published": "2004-02-09",
            "associated_pages": [branch.path],
        }
    )
    first = _document("first", "2004-02-10")
    last = _document("final", "2004-01-01")
    event = _document("event", "2004-02-07", "event")
    deck = _document("deck", "2004-02-08", "deck")
    _write_navigation(tmp_path, [branch, first, intro, event, deck, last])

    home = site_file(tmp_path, "/").read_text(encoding="utf-8")
    assert 'href="/random"' not in home
    for path in (first.path, "/articles", "/search"):
        page = site_file(tmp_path, path).read_text(encoding="utf-8")
        assert '<a href="/random">Random</a>' in page
        assert "random-article.js" not in page
    random_page = site_file(tmp_path, "/random").read_text(encoding="utf-8")
    assert 'src="/assets/random-article.js"' in random_page
    assert """data-groups='{"f": 2, "i": 1}'""" in random_page
    directory = tmp_path / "assets" / "random-articles"
    assert sorted(p.name for p in directory.iterdir()) == ["f.json", "i.json"]
    assert json.loads((directory / "f.json").read_text()) == [last.id, first.id]
    assert json.loads((directory / "i.json").read_text()) == [intro.id]


def test_random_skips_event_lists_in_article_columns(tmp_path: Path) -> None:
    """Keep reports and unrelated articles while removing standings from Random."""
    listings = [
        ("feature", "Round Fifteen Team Standings"),
        ("daily-deck", "Grand Prix Richmond Coverage Round 7 White Standings"),
        ("event-coverage", "ROUND 14 RESULTS"),
        ("feature", "Pro Tour-Los Angeles 2000Round 1 Results"),
        ("feature", "Pro Tour Return to Ravnica - Pairings Round 6"),
        ("uncategorised", "2013-14 Rookie of the Year Standings"),
        ("mtgo-standings", "Magic Online Championship"),
        ("magic-online-results", "Pauper Constructed League"),
        ("rptq-top-8-decklists", "Magic Origins RPTQ Madrid"),
        ("feature", "Top 8 Standard Decklists"),
        ("decks", "White-Blue Control"),
    ]
    excluded = [
        replace(_document(f"list{i}", "2014-03-08"), column_slug=column, title=title)
        for i, (column, title) in enumerate(listings)
    ]
    excluded.append(replace(_document("missing", ""), search_exclusion="Missing pool"))
    report = replace(
        _document("report", ""),
        column_slug="event-coverage",
        title="Round 6 Feature Match",
    )
    article = replace(_document("read", ""), title="The Build Around Contest Results!")
    _write_navigation(tmp_path, [*excluded, report, article])
    directory = tmp_path / "assets" / "random-articles"
    assert sorted(directory.iterdir()) == [directory / "r.json"]
    assert json.loads((directory / "r.json").read_text()) == [article.id, report.id]
    listing = site_file(tmp_path, "/articles/all").read_text()
    assert all(f'href="{doc.path}"' in listing for doc in excluded)


def test_random_uses_opening_headings_for_generic_event_titles(tmp_path: Path) -> None:
    """Tell a table from a match report when both have the same page title."""
    source = tmp_path / "en/articles/sample.md"
    source.parent.mkdir(parents=True)
    header = (
        "---\nid: sample\nkind: article\ntitle: Sideboard Online Event Coverage\n---\n"
    )
    table = "<table><tr><td>Rank</td></tr></table>"
    deck = '<section class="archive-deck" data-deck>Deck</section>'
    for body, eligible in (
        ("* * *", False),
        ("Sideboard Online Event Coverage", False),
        ("/default.asp?x=mtgevent/ptpra06/welcome", False),
        ("## Junior Super Series\n\n### Round 6 Standings\n\n" + table, False),
        ("## Round 13  \n Pairings per table\n\n" + table, False),
        ("## Round 8  \n Feature match\n\nThe standings were close.", True),
        (table, False),
        ("[Complete coverage of the Cup](/cup)\n\n# Round 4\n\n" + table, False),
        ("The finalists won every round.\n\n" + table, True),
        ('<table><tr><td><img src="/photo.jpg"></td></tr></table>', True),
        (deck, False),
        (deck + "\n\nHow the deck works.", True),
        (deck + "\n\nHow the decks differ.\n\n" + deck, True),
    ):
        source.write_text(header + body)
        assert ArticleSource.read(source, tmp_path).document.in_random is eligible


def test_random_minisites_without_articles(tmp_path: Path) -> None:
    """Use minisite paths even when there are no permanent article IDs."""
    site = Site(tmp_path)
    site.page("/books", "<h1>Books</h1>")
    site.navigation(VideoLibrary((), {}), minisites=[("/books", "Books")])
    page = site_file(tmp_path, "/random").read_text()
    assert """data-groups='{"sites": 1}'""" in page
    assert 'src="/assets/random-article.js"' in page
    assert json.loads((tmp_path / "assets/random-articles/sites.json").read_text()) == [
        "/books"
    ]


def test_no_random_page_without_destinations(tmp_path: Path) -> None:
    """Keep the Random link usable when the archive only contains events."""
    _write_navigation(tmp_path, [_document("event", "2004-02-07", "event")])
    page = site_file(tmp_path, "/random").read_text(encoding="utf-8")
    assert "There are no pages to choose from." in page
    assert "random-article.js" not in page


def test_author_table_groups_associated_article_pages(tmp_path: Path) -> None:
    """Keep the introduction in the author table and retain each branch page."""
    author = Person("author", "Author")
    branch = replace(_document("branch", "2004-02-05"), authors=(author,))
    unrelated = replace(
        _document("other", "2004-02-05"), title="Free Association", authors=(author,)
    )
    intro = Document.read(
        {
            "id": "intro",
            "kind": "article",
            "path": "/en/articles/intro",
            "title": "Free Association",
            "published": "2004-02-09",
            "authors": [{"slug": author.slug, "name": author.name}],
            "associated_pages": [branch.path],
        }
    )
    _write_navigation(tmp_path, [branch, intro, unrelated])

    for path in ("/authors/author", "/en/authors/author"):
        listing = site_file(tmp_path, path).read_text(encoding="utf-8")
        assert f'<td><a href="{intro.path}">Free Association</a></td>' in listing
        assert f'href="{unrelated.path}"' in listing
        assert f'href="{branch.path}"' not in listing

    article = ArticleSource(
        intro, f'<a href="{branch.path}" data-random-branch>Start</a>'
    ).render()
    assert f'data-associated-pages="[&#34;{branch.path}&#34;]"' in article
    assert f'<a href="{branch.path}" data-random-branch="">Start</a>' in article
    assert '<script type="module" src="/assets/associated-pages.js">' in article
    branch_page = site_file(tmp_path, branch.path).read_text(encoding="utf-8")
    assert "associated-pages.js" not in branch_page


def test_article_group_keeps_direct_links_and_collapses_listings(
    tmp_path: Path,
) -> None:
    """Link named parts from the introduction and list the group once."""
    author = Person("author", "Author")
    intro_path = "/en/articles/series/2008/intro"
    part = replace(
        _document("part", "2008-03-01"),
        authors=(author,),
        path="/en/articles/series/2008/part",
        column_slug="series",
        column="Series",
    )
    alias = replace(
        part,
        id="part-copy",
        path="/en/articles/feature/2008/part-copy",
        column_slug="feature",
        column="Feature",
    )
    intro_copy = replace(
        part, id="intro-copy", path="/en/articles/series/2008/intro-copy"
    )
    other = replace(alias, id="other", path="/en/articles/feature/2008/other")
    intro = Document.read(
        {
            "id": "intro",
            "kind": "article",
            "path": intro_path,
            "title": "Introduction",
            "published": "2008-03-01",
            "column_slug": "series",
            "column": "Series",
            "authors": [{"slug": author.slug, "name": author.name}],
            "associated_aliases": [intro_copy.path],
            "associated_pages": [
                {"path": part.path, "label": "Part A & B", "aliases": [alias.path]},
                {"path": part.path, "label": "Part B", "fragment": "part-b"},
            ],
        }
    )
    _write_navigation(tmp_path, [intro, part, intro_copy, alias, other])
    for route in (
        "/authors/author",
        "/en/authors/author",
        "/columns/series",
        "/en/articles/series",
    ):
        html = site_file(tmp_path, route).read_text(encoding="utf-8")
        assert f'href="{intro.path}"' in html
        for related in (part, intro_copy, alias):
            assert f'href="{related.path}"' not in html
            assert site_file(tmp_path, related.path).is_file()
    feature = site_file(tmp_path, "/columns/feature").read_text(encoding="utf-8")
    assert f'href="{other.path}"' in feature
    assert f'href="{alias.path}"' not in feature
    html = site_file(tmp_path, intro.path).read_text(encoding="utf-8")
    assert f'<a href="{part.path}">Part A &amp; B</a>' in html
    assert f'<a href="{part.path}#part-b">Part B</a>' in html
    assert "Article parts" in html
    assert "associated-pages.js" not in html


def test_article_tables_retain_title_italics(tmp_path: Path) -> None:
    """Keep italic spans visible in both the column and author tables."""
    document = Document.read(
        {
            "id": "planes",
            "kind": "article",
            "path": "/en/articles/flavor/2009/planes",
            "title": "The Planes of Planechase",
            "display_title": "The Planes of <i>Planechase</i>",
            "column_slug": "flavor",
            "column": "Flavor",
            "authors": [{"slug": "author", "name": "Author"}],
        }
    )
    _write_navigation(tmp_path, [document])
    for path in ("/authors/author", "/columns/flavor"):
        page = site_file(tmp_path, path).read_text(encoding="utf-8")
        assert f'<a href="{document.path}">The Planes of <i>Planechase</i></a>' in page


def test_event_listings_link_rounds_to_their_event(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Show which tournament each round belongs to, even without a date."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 2)
    toronto = "/en/events/2021/gptor19"
    new_jersey = "/it/events/2019/gpnj19"
    other = "/en/events/2020/gpother"
    league = "/en/events/2022/vintage-league-2022-10-23"
    event_names = {
        "gptor19": "Grand Prix Toronto 2019",
        "gpnj19": "Grand Prix New Jersey 2019",
    }
    documents = [
        replace(
            _document(identifier, published, "event"),
            lang=group.split("/")[1],
            path=f"{group}/{slug}",
            title=title,
        )
        for identifier, group, slug, title, published in (
            ("tor", toronto, "round-5", "Round 5 Results", "2019-02-07"),
            ("nj", new_jersey, "round-5", "Round 5 Results", "2019-01-26"),
            ("other", other, "round-5", "Round 5 Results", ""),
            ("format", toronto, "overview", "Modern Grand Prix", "2019-02-08"),
            ("league", league, "vintage-league", "Vintage League", "2022-10-23"),
        )
    ]
    _write_navigation(tmp_path, documents, event_names=event_names)

    for listing, group, slug, title in (
        ("/events/all/page/2", toronto, "round-5", event_names["gptor19"]),
        ("/events/all/page/2", new_jersey, "round-5", event_names["gpnj19"]),
        ("/events/by-type/grand-prix", toronto, "round-5", event_names["gptor19"]),
        (
            "/events/by-type/grand-prix/page/2",
            new_jersey,
            "round-5",
            event_names["gpnj19"],
        ),
        ("/events/by-type/grand-prix/page/2", other, "round-5", "gpother"),
        (
            "/events/by-type/grand-prix/modern",
            toronto,
            "round-5",
            event_names["gptor19"],
        ),
    ):
        page = site_file(tmp_path, listing).read_text(encoding="utf-8")
        start = page.index(f'<li><a href="{group}/{slug}">Round 5 Results</a>')
        row = page[start : page.index("</li>", start)]
        assert f'<a href="{group}">{title}</a>' in row
        assert f"<h1>{title}</h1>" in site_file(tmp_path, group).read_text(
            encoding="utf-8"
        )

    all_events = site_file(tmp_path, "/events/all").read_text(encoding="utf-8")
    assert f'<a href="{league}/vintage-league">Vintage League</a>' in all_events
    assert f'href="{league}"' not in all_events


def test_articles_landing_page(tmp_path: Path) -> None:
    """Use the landing page to direct readers to article directories."""
    articles = [_document(f"article-{day}", f"2024-01-{day:02}") for day in range(1, 9)]
    other_records = [
        _document("undated", ""),
        _document("later-event", "2024-02-01", "event"),
        _document("later-decklist", "2024-02-02", "decklist"),
    ]
    _write_navigation(tmp_path, articles + other_records)
    landing = site_file(tmp_path, "/articles").read_text(encoding="utf-8")

    assert "<h1>Articles</h1>" in landing
    assert "Browse 9 archived articles." in landing
    start = landing.index('aria-label="Browse articles"')
    browse = landing[start : landing.index("</nav>", start)]
    assert 'href="/search">Advanced search' in browse
    assert site_file(tmp_path, "/search").exists()
    for path in ("/columns", "/authors", "/years", "/articles/all"):
        assert f'href="{path}"' in browse
        assert site_file(tmp_path, path).exists()

    for entry in articles + other_records:
        assert f'href="{entry.path}"' not in landing
    assert landing.count("<script") == 1
    assert 'src="/assets/search-bar.js"' in landing


def test_search_filters_use_local_document_metadata(tmp_path: Path) -> None:
    """Offer localized filters for article and event scopes, including undated pages."""
    dated = replace(
        _document("article", "2024-05-15"),
        authors=(Person("markrosewater", "Mark Rosewater"),),
        column_slug="makingmagic",
        column="Making Magic",
    )
    undated = replace(
        _document("undated", "1970-01-01"),
        authors=dated.authors,
    )
    french = replace(
        _document("french", "2023-05-15"),
        lang="fr",
        path="/fr/articles/french",
        authors=(Person("author-fr", "Auteur français"),),
    )
    event = replace(
        _document("event", "2025-05-15", kind="event"),
        authors=(Person("event-author", "Event Reporter"),),
    )
    _write_navigation(tmp_path, [dated, undated, french, event])

    english = site_file(tmp_path, "/search").read_text(encoding="utf-8")
    translated = site_file(tmp_path, "/search/fr").read_text(encoding="utf-8")
    assert 'href="/search">Advanced search' in site_file(tmp_path, "/").read_text()
    assert '<input type="search" id="query" name="q"' in english
    for panel in (english, translated):
        assert panel.count('id="query"') == 1
        assert "connect-src 'self' https://search.ormos.uk;" in panel
        assert 'data-endpoint="https://search.ormos.uk/v1/search"' in panel
        assert 'id="advanced-search"' in panel
        assert 'name="title" type="text"' in panel
        assert 'name="body" type="text"' in panel
        assert 'name="author" type="text" list="search-author-options"' in panel
        assert 'id="edit-search"' in panel
        assert "Search in" not in panel
    for page in ("/", "/articles", "/authors", "/columns", dated.path, french.path):
        content = site_file(tmp_path, page).read_text()
        action = "/search/fr" if page == french.path else "/search"
        assert f'action="{action}"' in content
        assert content.count('id="query"') == 1
        assert 'src="/assets/search-bar.js"' in content
        assert "https://search.ormos.uk" not in content
    suggestions = json.loads((tmp_path / "assets/search-suggestions.json").read_text())
    assert suggestions["/authors/markrosewater"] == "Mark Rosewater"
    assert suggestions["/columns/makingmagic"] == "Making Magic"
    assert all(site_file(tmp_path, path).exists() for path in suggestions)
    assert (
        english.count('data-key="markrosewater" data-scopes="article text titles"') == 1
    )
    assert 'data-key="makingmagic" data-scopes="article text titles"' in english
    assert 'value="2024" data-scopes="article text titles"' in english
    assert 'value="undated" data-scopes="article text titles"' in english
    assert 'value="1970"' not in english
    assert 'value="2025" data-scopes="article text"' in english
    assert 'data-key="event-author" data-scopes="article text"' in english
    assert 'data-key="author-fr"' not in english
    assert (
        'data-key="author-fr" data-scopes="article text titles">Auteur français'
        in translated
    )
    assert 'data-key="markrosewater"' not in translated
    assert 'value="2023"' in translated


def test_search_identifies_transcript_only_languages(tmp_path: Path) -> None:
    """Keep separate language codes when only one has archive pages."""
    site = Site(tmp_path)
    site.add_document(replace(_document("example", "2009-01-01"), lang="hun"))
    clip = MediaSearchRecord("/videos/example", "Finals", "video", "hu", "Döntő")
    site.search_navigation((clip,))
    panel = site_file(tmp_path, "/search").read_text()
    assert 'data-path="/search/hu" data-transcripts-only' in panel
    assert 'data-path="/search/hun" data-transcripts-only' not in panel


def test_search_exclusion_keeps_article_and_column(tmp_path: Path) -> None:
    """Keep excluded articles in browse pages without adding search filters."""
    article = replace(
        _document("missing", "2012-02-02"),
        column_slug="series",
        column="Series",
        search_exclusion="Missing card pool.",
    )
    _write_navigation(tmp_path, [article, _document("other", "2013-12-05")])
    page = site_file(tmp_path, article.path).read_text()
    assert article.search_exclusion not in page
    assert (
        f'href="{article.path}"' in site_file(tmp_path, "/columns/series").read_text()
    )
    search = site_file(tmp_path, "/search").read_text()
    assert 'data-key="series"' not in search
    assert 'value="2012"' not in search
    assert 'value="2013"' in search


def test_search_filter_aliases_follow_directory_redirects(tmp_path: Path) -> None:
    """Include old author and column slugs only where their targets are options."""
    site = Site(tmp_path)
    site.add_document(
        replace(
            _document("article", "2024-05-15"),
            authors=(Person("writer", "Writer"),),
            column_slug="series",
            column="Series",
        )
    )
    site.add_document(replace(_document("other", "2024-05-16"), lang="fr"))
    site.navigation(VideoLibrary((), {}))
    site.redirect("/authors/older-name", "/authors/writer", "author-alias")
    site.redirect("/authors/old-name", "/authors/writer", "author-alias")
    site.redirect("/columns/old-series", "/columns/series", "path-history")
    site.redirect("/columns/series/page/2", "/columns/series", "path-history")
    site.search_navigation()

    english = site_file(tmp_path, "/search").read_text(encoding="utf-8")
    assert 'data-aliases="old-name older-name">Writer' in english
    assert 'data-aliases="old-series">Series' in english
    assert "data-aliases" not in site_file(tmp_path, "/search/fr").read_text()


def test_all_articles_preserves_pagination(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """List every article and link directly between the listing pages."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 2)
    articles = [_document(f"article-{day}", f"2024-01-{day:02}") for day in range(1, 6)]
    site = _write_navigation(tmp_path, articles)
    paths = ("/articles/all", "/articles/all/page/2", "/articles/all/page/3")
    rows = (articles[3:], articles[1:3], articles[:1])
    for index, (path, records) in enumerate(zip(paths, rows, strict=True), 1):
        page = site_file(tmp_path, path).read_text(encoding="utf-8")
        assert f'<link rel="canonical" href="{path}">' in page
        pagination = _pagination(page)
        assert page.index("</ol>") < page.index(pagination)
        active = '<span aria-current="page"><span class="visually-hidden">Page </span>'
        assert f"{active}{index}</span>" in pagination
        for number, target in enumerate(paths, 1):
            if number != index:
                assert (
                    f'<a href="{target}" aria-label="Page {number}">{number}</a>'
                    in pagination
                )
        assert f'<a href="{path}" aria-label="Page {index}">' not in pagination
        if index > 1:
            assert f'href="{paths[index - 2]}" rel="prev"' in pagination
        else:
            assert 'rel="prev"' not in pagination
        if index < len(paths):
            assert f'href="{paths[index]}" rel="next"' in pagination
        else:
            assert 'rel="next"' not in pagination
        for entry in articles:
            assert (f'href="{entry.path}"' in page) == (entry in records)
        if index > 1:
            old_path = f"/articles/page/{index}"
            assert old_path not in site.redirects
            assert not site_file(tmp_path, old_path).exists()

    assert "/articles/all/page/1" not in site.redirects
    assert not site_file(tmp_path, "/articles/all/page/1").exists()


def test_numbered_pagination_collapses_only_long_gaps(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep the endpoints and nearby pages visible with compact long gaps."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 1)
    articles = [
        _document(f"article-{day}", f"2024-01-{day:02}") for day in range(1, 13)
    ]
    cases = {
        7: {1: "1 2 3 4 5 6 7"},
        12: {
            1: "1 2 3 … 12",
            5: "1 2 3 4 5 6 7 … 12",
            6: "1 … 4 5 6 7 8 … 12",
            12: "1 … 10 11 12",
        },
    }
    for total, expected in cases.items():
        output = tmp_path / str(total)
        _write_navigation(output, articles[:total])
        for index, labels in expected.items():
            path = "/articles/all" if index == 1 else f"/articles/all/page/{index}"
            page = _pagination(site_file(output, path).read_text(encoding="utf-8"))
            assert re.findall(r">\s*(\d+|…)\s*</(?:a|span|li)>", page) == labels.split()
            assert page.count('<li aria-hidden="true">…</li>') == labels.count("…")


def test_articles_landing_page_without_dated_articles(tmp_path: Path) -> None:
    """Count an undated article on the landing page and list it in the archive."""
    undated = _document("undated", "1970-01-01")
    _write_navigation(tmp_path, [undated])
    landing = site_file(tmp_path, "/articles").read_text(encoding="utf-8")
    archive = site_file(tmp_path, "/articles/all").read_text(encoding="utf-8")

    assert "Browse 1 archived article." in landing
    assert f'href="{undated.path}"' in archive


def test_directory_limit_counts_rendered_utf8_bytes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Only split pages that exceed the budget, including escaping and multibyte text."""
    path = "/events/by-event"
    groups = [(f"/events/series-{i}", "日本語 & " * 40, i) for i in range(20)]
    Site(tmp_path / "full").groups_page(path, "Events", groups)
    original = site_file(tmp_path / "full", path).read_bytes()
    monkeypatch.setattr("ormos.site.MAX_DIRECTORY_BYTES", len(original))
    Site(tmp_path / "exact").groups_page(path, "Events", groups)
    assert site_file(tmp_path / "exact", path).read_bytes() == original

    monkeypatch.setattr("ormos.site.MAX_DIRECTORY_BYTES", len(original) - 1)
    site = Site(tmp_path / "over")
    site.groups_page(path, "Events", groups)
    paths = [path, f"{path}/page/2"]
    assert site.paths == set(paths)
    links = []
    for index, url in enumerate(paths, 1):
        content = site_file(site.output, url).read_bytes()
        assert len(content) < len(original)
        html = content.decode()
        assert f'<link rel="canonical" href="{url}">' in html
        assert (
            f'aria-current="page"><span class="visually-hidden">Page </span>{index}'
            in html
        )
        nav = _pagination(html)
        assert (
            f'href="{paths[1]}" rel="next"' in nav
            if index == 1
            else f'href="{path}" rel="prev"' in nav
        )
        links.extend(re.findall(r'href="(/events/series-\d+)"', html))
    assert links == [href for href, _, _ in groups]


def test_oversized_column_keeps_editions_together(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Measure global and localized tables independently after grouping editions."""
    monkeypatch.setattr("ormos.site.MAX_DIRECTORY_BYTES", 10500)
    rows = [
        replace(
            _document(f"item-{i:02}", "2024-01-01"),
            path=f"/en/articles/stories/2024/item-{i:02}",
            title="Story " + "xyz" * 42,
            column_slug="stories",
            column="Stories",
        )
        for i in range(50)
    ]
    translation = replace(
        rows[-1],
        lang="fr",
        id="french",
        path="/fr/articles/stories/2024/french",
        translation_of=rows[-1].id,
    )
    site = Site(tmp_path)
    site.column_pages("stories", "Stories", [translation, *reversed(rows)])
    assert "/fr/articles/stories/page/2" not in site.paths
    assert (
        "data-sort-scope" not in site_file(tmp_path, "/fr/articles/stories").read_text()
    )
    for path in ("/columns/stories", "/en/articles/stories"):
        pages = _directory_pages(site, path)
        assert all(len(page.encode()) <= 10500 for page in pages)
        assert all("data-sort-scope" in page for page in pages)
        collected = re.findall(
            r'<td[^>]*><a href="(/en/articles/[^"]+)"', "".join(pages)
        )
        assert collected == [row.path for row in rows]
        assert (translation.path in pages[-1]) == (path == "/columns/stories")


def test_paginated_author_preserves_roles_and_profile(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep both roles in order when a page contains writing and translations."""
    monkeypatch.setattr("ormos.site.MAX_DIRECTORY_BYTES", 12000)
    person = Person("writer", "Writer")
    profile = AuthorProfile("A biography", "/en/articles/item-00", date(2020, 1, 1))
    site = Site(tmp_path, author_profiles={person.slug: profile})
    records = [
        replace(
            _document(f"item-{i:02}", "2024-01-01"),
            title=f"Item {i} " + "abc" * 60,
            authors=(person,) if i < 17 else (),
            translated_by=(person,) if i >= 17 else (),
        )
        for i in range(40)
    ]
    site.author_navigation(records)
    for prefix in ("", "/en"):
        path = f"{prefix}/authors/writer"
        pages = _directory_pages(site, path)
        assert all(len(page.encode()) <= 12000 for page in pages)
        assert all("data-sort-scope" in page for page in pages)
        assert "A biography" in pages[0] and not any(
            "A biography" in page for page in pages[1:]
        )
        assert any("Written by" in page and "Translated by" in page for page in pages)
        assert "Written by" not in pages[-1]
        assert "Translated by" in pages[-1]
        assert re.findall(r'<td><a href="(/en/articles/[^"]+)"', "".join(pages)) == [
            doc.path for doc in records
        ]


def test_unsplittable_directory_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Reject an indivisible row instead of cutting its HTML or looping forever."""
    monkeypatch.setattr("ormos.site.MAX_DIRECTORY_BYTES", 4000)
    site = Site(tmp_path)
    with pytest.raises(ValueError, match="Directory row exceeds the HTML limit"):
        site.groups_page(
            "/events/by-event", "Events", [("/events/huge", "x" * 4000, 1)]
        )
    assert not site.paths


def test_author_tables_show_all_articles_in_date_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """List all articles in date order on global and localized author pages."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 4)
    articles = [
        replace(
            _document(slug, day),
            lang=language,
            path=f"/{language}/articles/feature/2024/{slug}",
            authors=(Person("alice", "Alice"),),
            column_slug="feature",
            column="Feature",
        )
        for slug, day, language in (
            ("undated", "", "fr"),
            ("same-b", "2024-06-01", "fr"),
            ("late", "2024-07-17", "fr"),
            ("english", "2023-12-15", "en"),
            ("early", "2024-01-01", "fr"),
            ("sentinel", "1969-12-31", "fr"),
            ("same-a", "2024-06-01", "fr"),
        )
    ]
    _write_navigation(tmp_path, articles)
    paths = {article.id: article.path for article in articles}

    french_rows = ("early", "same-a", "same-b", "late", "sentinel", "undated")
    for author, rows in (
        ("/authors/alice", ("english", *french_rows)),
        ("/fr/authors/alice", french_rows),
    ):
        page = site_file(tmp_path, author).read_text(encoding="utf-8")
        assert not site_file(tmp_path, f"{author}/page/2").exists()
        assert 'class="pagination"' not in page
        assert "data-sort-scope" not in page
        assert page.count(">Undated</td>") == 2
        assert 'datetime="1969-12-31"' not in page
        assert '<script type="module" src="/assets/column-sort.js"></script>' in page
        assert 'aria-sort="ascending"' in page
        assert re.findall(r'data-sort-key="([a-z]+)"', page) == [
            "date",
            "title",
            "column",
        ]
        table = page.split("<tbody>", 1)[1].split("</tbody>", 1)[0]
        assert re.findall(r'href="([^"]+)"', table) == [
            link for row in rows for link in (paths[row], "/columns/feature")
        ]


@pytest.mark.parametrize("prefix", ["By", "Compiled by"])
def test_joint_byline_links_each_author(tmp_path: Path, prefix: str) -> None:
    """Preserve the credit while listing the article under both writers."""
    document = Document.read(
        {
            "id": "story",
            "kind": "article",
            "lang": "en",
            "path": "/en/articles/story",
            "byline_prefix": prefix,
            "display_byline": "Carmen Handy & Aaron Sorrells",
            "authors": [
                {
                    "slug": "carmen",
                    "name": "Carmen Klomparens",
                    "byline": "Carmen Handy",
                },
                {"slug": "aaron", "name": "Aaron Sorrells"},
            ],
        }
    )
    _write_navigation(tmp_path, [document])
    article = site_file(tmp_path, document.path).read_text(encoding="utf-8")
    assert (
        f'<span>{prefix} <a href="/en/authors/carmen">Carmen Handy</a> &amp; '
        '<a href="/en/authors/aaron">Aaron Sorrells</a></span>' in article
    )
    assert (
        f'property="og:description" content="{prefix} Carmen Handy &amp; Aaron Sorrells"'
        in article
    )
    assert document.search_filters["author"] == {
        "carmen": "Carmen Klomparens",
        "aaron": "Aaron Sorrells",
    }
    for scope in ("", "/en"):
        for slug in ("carmen", "aaron"):
            profile = site_file(tmp_path, f"{scope}/authors/{slug}").read_text(
                encoding="utf-8"
            )
            assert profile.count(f'href="{document.path}"') == 1


def test_collective_byline_keeps_unnamed_writers_on_their_profiles(
    tmp_path: Path,
) -> None:
    """An article can name members of a team only in its body."""
    document = replace(
        _document("story", "2011-10-24"),
        authors=(Person("ryan", "Ryan Miller"), Person("jenna", "Jenna Helland")),
        display_byline="Ryan Miller and Team",
    )
    _write_navigation(tmp_path, [document])
    article = site_file(tmp_path, document.path).read_text(encoding="utf-8")
    assert '<a href="/en/authors/ryan">Ryan Miller</a> and Team' in article
    profile = site_file(tmp_path, "/authors/jenna").read_text(encoding="utf-8")
    assert f'href="{document.path}"' in profile


def test_translator_credits_and_profiles(tmp_path: Path) -> None:
    """Keep translation credits separate from authorship on articles and profiles."""
    translated = Document.read(
        {
            "id": "translated",
            "kind": "article",
            "path": "/ja/articles/translated",
            "lang": "ja",
            "authors": [{"slug": "alice", "name": "Alice"}],
            "translated_by": [
                {"slug": "bob", "name": "Bob", "byline": "B. Smith"},
                {"slug": "carol", "name": "Carol"},
            ],
        }
    )
    written = replace(
        _document("written", "2004-01-01"),
        path="/ja/articles/written",
        lang="ja",
        authors=(Person("bob", "Bob"),),
    )
    _write_navigation(tmp_path, [translated, written])

    article = site_file(tmp_path, translated.path).read_text(encoding="utf-8")
    author_link = '<a href="/ja/authors/alice">Alice</a>'
    assert f"<span>By {author_link}</span>" in article
    credits = article.partition("Translated by")[2].partition("</div>")[0]
    assert '<a href="/ja/authors/bob">B. Smith</a>' in credits
    assert '<a href="/ja/authors/carol">Carol</a>' in credits
    assert translated.search_filters["author"] == {"alice": "Alice"}

    directory = site_file(tmp_path, "/authors").read_text(encoding="utf-8")
    assert 'href="/authors/bob">Bob</a> <span class="count">2</span>' in directory
    assert 'href="/authors/carol">Carol</a> <span class="count">1</span>' in directory
    for prefix in ("", "/ja"):
        bob = site_file(tmp_path, f"{prefix}/authors/bob").read_text(encoding="utf-8")
        carol = site_file(tmp_path, f"{prefix}/authors/carol").read_text(
            encoding="utf-8"
        )
        assert "<h2>Written by</h2>" in bob
        assert "<h2>Written by</h2>" not in carol
        originals, translations = bob.split("<h2>Translated by</h2>")
        assert f'href="{written.path}"' in originals
        assert f'href="{translated.path}"' not in originals
        for table in (translations, carol.partition("<h2>Translated by</h2>")[2]):
            assert f'href="{written.path}"' not in table
            assert f'href="{translated.path}"' in table
            assert author_link in table


def test_author_directory_counts_a_self_translation_once(tmp_path: Path) -> None:
    """Count distinct articles even if a writer also translated their own work."""
    alice = Person("alice", "Alice")
    article = replace(
        _document("article", "2004-01-01"), authors=(alice,), translated_by=(alice,)
    )
    _write_navigation(tmp_path, [article])
    directory = site_file(tmp_path, "/authors").read_text(encoding="utf-8")
    assert 'href="/authors/alice">Alice</a> <span class="count">1</span>' in directory


def test_column_tables_show_all_articles_in_date_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """List all articles in date order on global and localized column pages."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 2)
    articles = {
        slug: replace(
            _document(slug, day),
            lang=language,
            path=f"/{language}/articles/{path_column}/{day[:4] or 'undated'}/{slug}",
            column_slug="feature",
            column="Feature",
            authors=(Person("alice", "Alice"),),
        )
        for slug, day, language, path_column in (
            ("late", "2024-07-17", "fr", "feature"),
            ("undated", "", "fr", "feature"),
            ("english", "2023-03-01", "en", "previous-column"),
            ("early", "2004-12-17", "fr", "previous-column"),
        )
    }
    _write_navigation(tmp_path, list(articles.values()))

    assert not site_file(tmp_path, "/columns/feature/year/2024").exists()
    assert not site_file(tmp_path, "/fr/articles/feature/2024").exists()
    assert not site_file(tmp_path, "/fr/articles/feature/undated").exists()
    assert site_file(tmp_path, "/years/2024").exists()

    english_directory = site_file(tmp_path, "/en/articles").read_text(encoding="utf-8")
    assert 'href="/en/articles/feature"' in english_directory
    english_column = site_file(tmp_path, "/en/articles/feature").read_text(
        encoding="utf-8"
    )
    english_article = site_file(tmp_path, articles["english"].path).read_text(
        encoding="utf-8"
    )
    assert f'href="{articles["english"].path}"' in english_column
    assert 'href="/en/articles/feature"' in english_article

    for column, rows in (
        ("/columns/feature", ("early", "english", "late", "undated")),
        ("/fr/articles/feature", ("early", "late", "undated")),
    ):
        page = site_file(tmp_path, column).read_text(encoding="utf-8")
        assert not site_file(tmp_path, f"{column}/page/2").exists()
        assert 'class="pagination"' not in page
        assert 'aria-label="Years"' not in page
        assert "data-sort-scope" not in page
        assert '<script type="module" src="/assets/column-sort.js"></script>' in page
        assert '<th scope="col" aria-sort="ascending">' in page
        assert re.findall(r'data-sort-key="([a-z]+)"', page) == [
            "date",
            "title",
            "author",
        ]
        table = page.split("<tbody>", 1)[1].split("</tbody>", 1)[0]
        assert re.findall(r'href="([^"]+)"', table) == [
            link
            for row in rows
            for link in (articles[row].path, f"/{articles[row].lang}/authors/alice")
        ]
        assert 'data-sort-value="2004-12-17"' in table
        assert table.count(">Undated</td>") == 1
