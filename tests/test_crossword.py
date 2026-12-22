"""Exercise the shared article and set crossword renderer."""

import json
from gzip import decompress
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.content import render_body, render_content_page
from ormos.paths import site_file, write_new

_PUZZLE = """<section class="crossword">

    ..#
    ...
    #..

## Across

**1.** First

**3.** Second

**5. A *Lorwyn* clue**

## Down

**1.** One

**2.** Two

**4.** Three

</section>
"""

_NOTE = """<div class="archive-note">

Recovered from [the original](/original). <script>alert(1)</script>

</div>
"""


def test_crossword_pages(tmp_path: Path) -> None:
    """Preserve formatting, number the grid and load controls on puzzle pages only."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    article = "/en/articles/arcana/2007/09-19-crossword"
    write_new(
        root / f"content{article}.md",
        f"---\nid: l\nkind: article\npath: {article}\ntitle: Lorwyn\n---\n"
        + _PUZZLE
        + "\n"
        + _NOTE,
    )
    write_new(
        root / "sets/future-sight/index.md",
        "---\ntitle: Future Sight\nreleased: '2007-05-04'\ncategory: Expansion\n"
        "source:\n  url: http://www.wizards.com/futuresight\n---\n" + _NOTE,
    )
    solved = _PUZZLE.replace("    ..#\n    ...\n    #..", "    AB#\n    CDE\n    #FG")
    solved = solved.replace(
        "</section>",
        "<details><summary>Reward</summary>Preview</details>\n\n</section>",
    )
    write_new(
        root / "sets/future-sight/minisite/xword.md",
        "---\nlabel: Tomorrow's Puzzle\nsource:\n  url: http://www.wizards.com/xword\n---\n"
        + solved,
    )
    (root / "data").mkdir()
    ArchiveBuilder(root, root / "data", output, 1).build()
    lorwyn = site_file(output, article).read_text()
    future = site_file(output, "/sets/future-sight/minisite/xword").read_text()
    hub = site_file(output, "/sets/future-sight").read_text()
    for page in (lorwyn, future):
        assert page.count('class="block"') == 2
        assert page.count('data-across="') == 7
        assert '<span data-across="3" data-down="2"></span>' in page
        assert '<span data-across="3" data-down="4"><small>4</small></span>' in page
        assert "<strong>A <em>Lorwyn</em> clue</strong>" in page
        assert "column-sort.js" not in page
        for asset in ("crossword.css", "crossword.js"):
            assert f'"/assets/{asset}"' in page
            assert (output / "assets" / asset).is_file()
            assert asset not in hub
    assert "data-solution=" not in lorwyn
    assert "Check answers" not in lorwyn
    assert "Check answers" in future
    assert 'data-solution="ABCDEFG"' in future
    assert "AB#" not in future
    assert "<details><summary>Reward</summary>Preview</details>" in future
    assert "<details>" not in lorwyn
    for page in (lorwyn, hub):
        assert (
            '<div class="archive-note" role="note" data-pagefind-ignore><strong>Archivist:</strong>'
            in page
        )
        assert '<a href="/original">the original</a>' in page
        assert "<script>alert(1)</script>" not in page

    indexed = [
        json.loads(decompress(path.read_bytes()).removeprefix(b"pagefind_dcd"))[
            "content"
        ]
        for path in (output / "pagefind").glob("part-*/fragment/*.pf_fragment")
    ]
    assert sum("A Lorwyn clue" in text for text in indexed) == 2
    assert all("ABCDEFG" not in text for text in indexed)
    assert all(
        "Archivist:" not in text and "Recovered from" not in text for text in indexed
    )


@pytest.mark.parametrize(
    "broken",
    [
        _PUZZLE.replace("..#", ".#"),
        _PUZZLE.replace("..#", "AB#"),
        _PUZZLE.replace("**4.", "**3."),
        _PUZZLE.replace("## Down", "## Across"),
    ],
)
def test_invalid_crossword(broken: str) -> None:
    """Reject incomplete grids and clues that point at the wrong squares."""
    with pytest.raises(ValueError, match="crossword|Crossword"):
        render_content_page(
            "standalone.html", "Crossword", "/xword", render_body(broken)
        )


_ACROSTIC = """<section class="acrostic">

    A#B
    CD#

## Clues

**A.** First *answer*
`3 1`

**B.** Second
`4 2`

</section>
"""


def test_acrostic_minisite(tmp_path: Path) -> None:
    """Resolve the archived puzzle link and keep the answer grid out of search."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    folder = root / "sets/morningtide"
    url = "http://www.wizards.com/default.asp?x=magic/morningtide/acrostic"
    path = "/sets/morningtide/minisite/acrostic"
    article = "/en/articles/makingmagic/2008/01-14-but-wait-theres-more"
    alias = "http://archive.wizards.com/Magic/Magazine/Article.aspx?x=magic/morningtide/acrostic"
    write_new(
        root / f"content{article}.md",
        f"---\nid: m\nkind: article\npath: {article}\ntitle: More\n---\n"
        f"[this puzzle](https://web.archive.org/web/20080114000000/{alias})",
    )
    write_new(
        folder / "index.md",
        "---\ntitle: Morningtide\nreleased: '2008-02-01'\ncategory: Expansion\n"
        "source:\n  url: http://www.wizards.com/morningtide\n---\n"
        f"[Acrostic](https://web.archive.org/web/20080509092816/{url})",
    )
    write_new(
        folder / "minisite/acrostic.md",
        f"---\nlabel: Acrostic\nsource:\n  url: {url}\naliases:\n- {alias}\n---\n"
        + _ACROSTIC,
    )
    (root / "data").mkdir()
    ArchiveBuilder(root, root / "data", output, 1).build()
    hub = site_file(output, "/sets/morningtide").read_text()
    assert f'href="{path}">Acrostic</a>' in hub
    assert f'href="{path}">this puzzle</a>' in site_file(output, article).read_text()
    assert "acrostic.js" not in hub
    page = site_file(output, path).read_text()
    assert 'src="/assets/acrostic.js"' in page
    assert "crossword.js" not in page
    assert (output / "assets/word-puzzle.js").is_file()
    assert (output / "assets/acrostic.js").is_file()
    assert 'data-solution="ABCD"' in page
    assert "A#B" not in page
    assert page.count('class="block"') == 2
    assert page.count("data-number=") == 8
    assert "<small>1A</small>" in page and "<small>4B</small>" in page
    assert "First <em>answer</em>" in page
    assert page.index("<small>3</small>") < page.index("<small>1</small>")
    indexed = [
        json.loads(decompress(file.read_bytes()).removeprefix(b"pagefind_dcd"))[
            "content"
        ]
        for file in (output / "pagefind").glob("part-*/fragment/*.pf_fragment")
    ]
    assert sum("First answer" in text for text in indexed) == 1
    assert all(
        "1A" not in text and "3 1" not in text and "ABCD" not in text
        for text in indexed
    )


@pytest.mark.parametrize(
    "broken",
    [
        _ACROSTIC.replace("A#B", "AB"),
        _ACROSTIC.replace("A#B", "A#."),
        _ACROSTIC.replace("3 1", "3 2"),
        _ACROSTIC.replace("3 1", "3"),
        _ACROSTIC.replace("4 2", "5 2"),
        _ACROSTIC.replace("**B.", "**C."),
        _ACROSTIC.replace("## Clues", "## Across"),
    ],
)
def test_invalid_acrostic(broken: str) -> None:
    """Reject bad rows and incomplete or ambiguous clue mappings."""
    with pytest.raises(ValueError, match="[Aa]crostic"):
        render_content_page(
            "standalone.html", "Acrostic", "/acrostic", render_body(broken)
        )
