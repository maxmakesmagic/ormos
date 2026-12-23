"""Check the Treasure Chests column and search across its published tables."""

import json
from pathlib import Path

from ormos.build import ArchiveBuilder
from ormos.paths import site_file, write_new


def test_treasure_chests_column(tmp_path: Path) -> None:
    """Keep revisions as articles and limit the extra search to their column."""
    source = tmp_path / "source"
    data = source / "data"
    data.mkdir(parents=True)
    column = "/en/articles/treasure-chests"
    guide = f"{column}/undated/announcements"
    first = f"{column}/2026/05-18-card-list"
    revised = first + "-revised"
    news = "/en/articles/magiconline/2018/04-11-dominaria"
    bodies = {
        first: '<table><tr id="b1-0"><td>Scalding Tarn</td></tr></table>',
        revised: (
            '<h2 id="b1">Curated Change List</h2><table>'
            '<tr id="b2-header"><th>Card</th><th>Delta</th></tr>'
            '<tr id="b2-1"><td>Boom &amp; Bust</td><td>+6</td></tr></table>'
            "<table><tr><td>Comparison</td></tr></table>"
        ),
        guide: (
            f'<a href="{news}">Dominaria</a>\n\n'
            '<table><tr id="news-2023-01-26-b0-0"><td>Foil</td></tr></table>'
        ),
    }
    for path, key in ((first, "early"), (revised, "late"), (guide, "guide")):
        published = "" if path == guide else "published: '2026-05-18'\n"
        write_new(
            source / f"content{path}.md",
            f"---\nid: {key}\nkind: article\npath: {path}\n{published}"
            "column: Treasure Chests\ncolumn_slug: treasure-chests\n---\n"
            f"{bodies[path]}",
        )
    write_new(
        source / f"content{news}.md",
        f"---\nid: news\nkind: article\npath: {news}\ncolumn_slug: magiconline\n"
        "title: Dominaria\npublished: '2018-04-11'\n---\n"
        "<h2>League schedule</h2>"
        '<table><tr id="news-2018-04-11-b5-header"><td>Card</td></tr>'
        '<tr id="news-2018-04-11-b5-1"><td><em>Abeyance</em></td></tr></table>'
        "<table><tr><td>League prizes</td></tr></table>",
    )
    write_new(
        source / "content/other.md",
        "---\nid: other\nkind: article\npath: /en/articles/other/2026/05-18-other\n"
        "column: Other\ncolumn_slug: other\n---\n",
    )
    output = tmp_path / "site"
    ArchiveBuilder(source, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text(encoding="utf-8")

    for path in ("/columns/treasure-chests", column):
        listing = page(path)
        assert "<h1>Treasure Chests</h1>" in listing
        assert 'class="column-table"' in listing
        assert listing.count('id="year-2026"') == 1
        assert 'href="#year-2026"' in listing
        assert listing.index(f'href="{first}"') < listing.index(f'href="{revised}"')
        assert f'href="{guide}"' in listing
        assert 'src="/assets/history-search.js"' in listing
    assert "/columns/treasure-chests" in page("/columns")
    assert "treasure-chests" not in page("/minisites")
    assert "treasure-chests" not in page("/columns/other")
    assert 'value="treasure-chests"' in page("/search")
    assert f'href="{column}"' in page(first)
    for version in (first, revised, guide):
        assert 'href="/assets/history.css"' in page(version)
        assert 'data-history="treasure-chests"' in page(version)
        assert 'id="compare"' not in page(version)
    assert 'href="/assets/history.css"' not in page(news)
    assert 'id="b1-0"' in page(first)
    assert f'href="{revised}"' in page("/id/late")
    sitemap = (output / "sitemap-001.xml").read_text(encoding="utf-8")
    assert all(f"{path}</loc>" in sitemap for path in (first, revised, guide))

    assert (output / "assets/history.css").is_file()
    assert (output / "assets/history-search.js").is_file()
    assets = output / "assets/treasure-chests"
    assert {p.name for p in assets.iterdir()} == {"tables.json"}
    tables = json.loads((assets / "tables.json").read_bytes())
    assert [(t["url"], t["type"], t["header"]) for t in tables] == [
        (f"{first}#b1", "lists", False),
        (f"{revised}#b2", "changes", True),
        (f"{news}#news-2018-04-11-b5", "news", True),
        (f"{guide}#news-2023-01-26-b0", "news", False),
    ]
    assert tables[1]["rows"] == [["Card", "Delta"], ["Boom & Bust", "+6"]]
    assert tables[2]["rows"] == [["Card"], ["Abeyance"]]
    assert tables[2]["heading"] == "Dominaria"
    assert tables[3]["date"] == "2023-01-26"
