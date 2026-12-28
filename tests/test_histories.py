"""Exercise history navigation and table lookup across changes of URL and date."""

import json
from pathlib import Path

from ormos.build import ArchiveBuilder
from ormos.paths import site_file, write_new


def test_article_histories(tmp_path: Path) -> None:
    """Preserve old permalinks and compare visible rows, including repeated cards."""
    source = tmp_path / "source"
    data = source / "data"
    data.mkdir(parents=True)
    first = "/en/articles/vanguard/undated/first"
    faq = "/en/articles/faq/2005/04-28-vanguard"
    first_pack = "/en/articles/player-rewards/2017/07-31-player-rewards"
    second_pack = f"{first_pack}-revised"

    def version(
        path: str, key: str, series: str, seen: str, published: str, rows: list[str]
    ) -> None:
        slug = path.split("/")[3]
        body = "".join(
            f'<tr id="b0-{i}"><td>{row}</td></tr>' for i, row in enumerate(rows)
        )
        write_new(
            source / f"content{path}.md",
            f"---\nid: {key}\nkind: article\npath: {path}\ntitle: {key}\n"
            f"column_slug: {slug}\ncolumn: {slug.title()}\npublished: '{published}'\n"
            f"history:\n  series: {series}\n  first_seen: '{seen}'\n---\n"
            f'<p>Source note for {key}</p>\n<div id="transcript"><table>{body}</table></div>',
        )

    version(
        first,
        "first",
        "vanguard",
        "2005-05-01",
        "",
        ['Momir <img alt="{0}" src="https://i.ormos.uk/zero.gif">'],
    )
    version(
        faq,
        "faq",
        "vanguard",
        "2005-08-18",
        "2005-04-28",
        ['Momir <img alt="{X}" src="https://i.ormos.uk/x.gif">'],
    )
    version(
        first_pack,
        "one",
        "player-rewards",
        "2017-08-06",
        "2017-07-31",
        ["Island", "Island", "Forest"],
    )
    version(
        second_pack,
        "two",
        "player-rewards",
        "2017-11-24",
        "2017-07-31",
        ["Island", "Forest", "Fire &amp; Ice"],
    )
    # A new column can supply its history entirely through article metadata.
    other = "/en/articles/weekly-lists/undated/first"
    version(other, "weekly", "weekly-lists", "2010-03-14", "", ["Forest"])
    guide = "/en/articles/player-rewards/undated/announcements"
    write_new(
        source / f"content{guide}.md",
        f"---\nid: guide\nkind: article\npath: {guide}\n"
        "column_slug: player-rewards\ncolumn: Player Rewards\n---\nGuide",
    )
    output = tmp_path / "site"
    ArchiveBuilder(source, data, output, 1, pagefind_cache=tmp_path / "cache").build()

    def page(path: str) -> str:
        return site_file(output, path).read_text(encoding="utf-8")

    for path in ("/columns/weekly-lists", "/en/articles/weekly-lists"):
        assert 'data-series="weekly-lists"' in page(path)
        assert 'src="/assets/history-search.js"' in page(path)
        assert "Treasure Chests" not in page(path)
    assert 'data-history="weekly-lists"' in page(other)
    assert (output / "assets/weekly-lists/tables.json").is_file()
    for path in (first, faq, first_pack, second_pack, guide, other):
        assert 'href="/assets/history.css"' in page(path)
        assert "history-search.js" not in page(path)
    assert 'data-history="player-rewards"' in page(guide)
    assert "version-links" not in page(guide)
    assert f'href="{guide}"' in page(second_pack)
    assert "history-search.js" not in page("/columns/faq")
    assert "history.css" not in page("/columns/faq")
    for path in ("/columns/vanguard", "/en/articles/vanguard"):
        index = page(path)
        assert index.index(f'href="{first}"') < index.index(f'href="{faq}"')
        assert "First seen" in index
        assert index.count('id="year-2005"') == 1
        assert 'data-series="vanguard"' in index
    assert "First seen" not in page("/columns/faq")
    assert f'href="{faq}"' in page("/columns/faq")
    assert f'href="{faq}" rel="next"' in page(first)
    assert f'href="{first}" rel="prev"' in page(faq)
    assert 'href="/en/articles/vanguard#year-2005"' in page(faq)
    assert '<meta property="article:published_time"' not in page(first)
    assert 'content="2005-04-28"' in page(faq)
    assert "<li>Momir {0}</li>" in page(faq)
    assert "<li>Momir {X}</li>" in page(faq)
    assert 'id="compare"' not in page(first_pack)
    changes = page(second_pack).split('id="compare"', 1)[1].split("</details>", 1)[0]
    assert changes.count("Island") == 1
    assert "Forest" not in changes
    assert "Fire &amp; Ice" in changes
    assert "Source note" not in changes
    for slug, paths in (
        ("vanguard", [first, faq]),
        ("player-rewards", [first_pack, second_pack]),
    ):
        tables = json.loads((output / "assets" / slug / "tables.json").read_bytes())
        assert [table["url"] for table in tables] == [p + "#b0" for p in paths]
        if slug == "vanguard":
            assert tables[1]["rows"] == [["Momir {X}"]]
        else:
            assert [table["date"] for table in tables] == ["2017-08-06", "2017-11-24"]
