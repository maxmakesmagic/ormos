"""Turn an archived crossword's block pattern and clues into a numbered grid."""

from __future__ import annotations

import re
from hashlib import sha256
from typing import NamedTuple

from markupsafe import Markup

from .html import render_template


class Square(NamedTuple):
    """Record both words that cross a letter and its optional printed number."""

    across: int
    down: int
    number: int | None


def _grid(rows: list[str]) -> list[list[Square | None]]:
    if not rows or any(len(row) != len(rows) for row in rows):
        raise ValueError("Expected a square crossword grid")

    grid: list[list[Square | None]] = []
    number = 0
    for y, row in enumerate(rows):
        line: list[Square | None] = []
        for x, char in enumerate(row):
            if char == "#":
                line.append(None)
                continue
            left = line[-1] if x else None
            above = grid[-1][x] if y else None
            start = not left or not above
            if start:
                number += 1
            line.append(
                Square(
                    left.across if left else number,
                    above.down if above else number,
                    number if start else None,
                )
            )
        grid.append(line)
    return grid


def _clues(html: str, numbers: set[int]) -> list[tuple[int, Markup]]:
    # Preserve emphasis on the original preview clues. All HTML passed here
    # has already been through the article sanitizer.
    clues = []
    for paragraph in html.strip().split("</p>"):
        if not paragraph.strip():
            continue
        match = re.fullmatch(
            r"\s*<p><strong>(\d+)\.(</strong>)?\s*(.+)", paragraph, re.DOTALL
        )
        if not match:
            raise ValueError("Expected a numbered crossword clue")
        text = match[3] if match[2] else "<strong>" + match[3]
        clues.append((int(match[1]), Markup(text)))
    if not clues or [n for n, _ in clues] != sorted(numbers):
        raise ValueError("Crossword clues do not match the numbered squares")
    return clues


def render_crossword(body: str) -> str:
    """Render one puzzle in sanitized article or minisite HTML."""
    before, _, rest = body.partition('<section class="crossword">')
    puzzle, end, after = rest.partition("</section>")
    puzzle, details, reward = puzzle.partition("<details>")
    match = re.fullmatch(
        r"\s*<pre><code>([A-Z.#\n]+)</code></pre>\s*<h2>Across</h2>(.*?)<h2>Down</h2>(.*)",
        puzzle,
        re.DOTALL,
    )
    if not match or not end:
        raise ValueError("Expected a crossword grid followed by Across and Down clues")
    rows = match[1].splitlines()
    grid = _grid(rows)
    letters = "".join(rows).replace("#", "")
    if "." in letters and letters.strip("."):
        raise ValueError("Expected a complete crossword solution or a blank grid")
    # Keep the reconstruction in the source. Publish only the whole-grid digest.
    solution = sha256(letters.encode()).hexdigest() if "." not in letters else None
    cells = [cell for row in grid for cell in row if cell]
    return (
        before
        + render_template(
            "crossword.html",
            grid=grid,
            solution=solution,
            reward=Markup(details + reward),
            across=_clues(match[2], {c.across for c in cells}),
            down=_clues(match[3], {c.down for c in cells}),
        )
        + after
    )
