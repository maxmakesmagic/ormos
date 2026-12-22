"""Render numbered grids and clues for archived crosswords and acrostics."""

from __future__ import annotations

import re
from itertools import count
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


def _acrostic(rows: list[str], html: str, solution: str | None, reward: Markup) -> str:
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Expected a rectangular acrostic grid")
    numbers = count(1)
    grid = [[None if char == "#" else next(numbers) for char in row] for row in rows]
    if not html.startswith("<h2>Clues</h2>"):
        raise ValueError("Expected acrostic clues after the grid")
    labels: dict[int, str] = {}
    clues: list[tuple[str, Markup, list[int]]] = []
    for item in html.removeprefix("<h2>Clues</h2>").split("</p>"):
        if not item.strip():
            continue
        match = re.fullmatch(
            r"\s*<p><strong>([A-Z])\.</strong>\s+(.+?)\s+<code>([0-9]+(?: [0-9]+)*)</code>",
            item,
            re.DOTALL,
        )
        if not match or match[1] != chr(ord("A") + len(clues)):
            raise ValueError("Expected a lettered acrostic clue and its square numbers")
        positions = [int(n) for n in match[3].split()]
        for n in positions:
            if n in labels:
                raise ValueError("Duplicate acrostic square")
            labels[n] = match[1]
        clues.append((match[1], Markup(match[2]), positions))
    squares = {number for row in grid for number in row if number}
    if not labels or labels.keys() != squares:
        raise ValueError("Acrostic clues do not match the numbered squares")
    return render_template(
        "acrostic.html",
        grid=grid,
        labels=labels,
        clues=clues,
        solution=solution,
        reward=reward,
    )


def render_puzzle(body: str, kind: str) -> str:
    """Render one word puzzle in sanitized article or minisite HTML."""
    before, _, rest = body.partition(f'<section class="{kind}">')
    puzzle, end, after = rest.partition("</section>")
    puzzle, details, contents = puzzle.partition("<details>")
    reward = Markup(details + contents)
    match = re.fullmatch(
        r"\s*<pre><code>([A-Z.#\n]+)</code></pre>\s*(.*)", puzzle, re.DOTALL
    )
    if not match or not end:
        raise ValueError(f"Expected a {kind} grid followed by clues")
    rows = match[1].splitlines()
    letters = "".join(rows).replace("#", "")
    if "." in letters and letters.strip("."):
        raise ValueError(f"Expected a complete {kind} solution or a blank grid")
    # The browser checks only the fillable squares, in reading order.
    solution = letters if "." not in letters else None
    if kind == "acrostic":
        return before + _acrostic(rows, match[2], solution, reward) + after

    clues = re.fullmatch(r"<h2>Across</h2>(.*?)<h2>Down</h2>(.*)", match[2], re.DOTALL)
    if not clues:
        raise ValueError("Expected Across and Down crossword clues")
    grid = _grid(rows)
    cells = [cell for row in grid for cell in row if cell]
    return (
        before
        + render_template(
            "crossword.html",
            grid=grid,
            solution=solution,
            reward=reward,
            across=_clues(clues[1], {c.across for c in cells}),
            down=_clues(clues[2], {c.down for c in cells}),
        )
        + after
    )
