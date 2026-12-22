"""Exercise the shared article and set crossword renderer."""

import json
from gzip import decompress
from hashlib import sha256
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
    assert "Check answers" not in lorwyn
    assert "Check answers" in future
    assert f'data-solution="{sha256(b"ABCDEFG").hexdigest()}"' in future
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
