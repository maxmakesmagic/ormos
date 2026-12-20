"""Publish the dated Sealed Deck Builder exercises and mark incomplete pools."""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from itertools import chain
from pathlib import Path
from typing import TYPE_CHECKING

from .html import render_page

if TYPE_CHECKING:
    from .site import Site

_LANDS = {
    "W": ("white", "Plains"),
    "U": ("blue", "Island"),
    "B": ("black", "Swamp"),
    "R": ("red", "Mountain"),
    "G": ("green", "Forest"),
}
_POOL_SIZE = 6 * 14
# Archived sbd_logo.jpg and sealedDeckBuilderButton_Static.jpg. Some captures
# lost the popup URLs, leaving these images as the only activity markers.
_LOGO = "8f57e4b08c8c1b3906874db03a9ee7479293d6a0548f61bfaa596063c7707abe.jpg"
_BUTTON = "2a7aeaff64c1d7acc7979f9abccf68735c2248a25e8558e02a20f16bc81a0408.jpg"
_TEXT_LINK = re.compile(
    r'<a href="(?:#|[^"]*wizards\.com/[^"]*)">[^<]*Sealed Deck Builder[^<]*</a>'
    r'|<a href="[^"]*/magic/sealeddeckbuilder/index\.html[^"]*">[^<]+</a>',
    re.IGNORECASE,
)
_COST_SYMBOL = re.compile(r"[WUBRG]/[WUBRG]|[WUBRGX]|\d+")


def _quantities(pool: dict) -> Counter[int]:
    """Count Multiverse IDs in the boosters or reconstruct a lower bound."""
    known: Counter[int] = Counter()
    for deck in pool.get("decks", []):
        # The decks used the same pool. Only copies in a single list add up.
        known |= Counter(deck["cards"])

    if "packs" in pool:
        packs = pool["packs"]
        if len(packs) != 6 or any(len(pack) != 14 for pack in packs):
            raise ValueError(f"Expected six boosters for {pool['draftid']}")
        cards = Counter(chain.from_iterable(packs))
        if not known <= cards:
            raise ValueError(f"Decks exceed the original pool for {pool['draftid']}")
        return cards

    if not 0 < known.total() <= _POOL_SIZE:
        raise ValueError(f"Invalid reconstructed pool for {pool['draftid']}")
    return known


def mark_unknown_decks(body: str, title: str, pool: dict | None) -> str:
    """Place one notice per exercise on its parent page, before the controls."""
    # Only the original XML gives us the packs, including every unused card.
    if pool is not None and "packs" in pool:
        return body
    if pool is not None or title.startswith("Sealed Deck Builder:"):
        positions = [max(0, body.find("<a "))]
    elif _BUTTON in body:
        # Event reports can have several exercises, each with its own button.
        positions = [m.start() for m in re.finditer(re.escape(_BUTTON), body)]
    elif _LOGO in body:
        positions = [body.index(_LOGO)]
    elif "Sealed Deck Builder" in body or "/magic/sealeddeckbuilder/" in body:
        positions = [m.start() for m in _TEXT_LINK.finditer(body)]
    else:
        return body

    message = "The full deck contents are unknown."
    if pool is not None:
        count = _quantities(pool).total()
        message += f" The builder includes {count} of {_POOL_SIZE} cards."
    note = f'<p class="sealed-deck-note" data-pagefind-ignore>{message}</p>\n'
    for position in reversed(positions):
        start = max(0, body.rfind("<p>", 0, position))
        body = body[:start] + note + body[start:]
    return body


def _mana_file(symbol: str) -> str:
    if symbol.isdigit():
        return f"colorless{symbol}"
    if symbol in {"T", "X"}:
        return "tap" if symbol == "T" else "x"
    return "-".join(_LANDS[color][0] for color in symbol.split("/"))


@dataclass(frozen=True, slots=True)
class SealedDecks:
    """Share the same pool records between the parent pages and the popups."""

    pools: list[dict]
    catalogue: dict[int, dict]

    @classmethod
    def read(cls, data: Path) -> SealedDecks:
        """Load original boosters, submitted decks and their card printings."""
        source = data / "sealed-decks.json"
        if not source.is_file():
            return cls([], {})
        archive = json.loads(source.read_bytes())
        return cls(archive["pools"], {c["id"]: c for c in archive["cards"]})

    def by_article(self) -> dict[str, dict]:
        """An exercise can appear in several columns on the same day."""
        return {article: pool for pool in self.pools for article in pool["articles"]}

    def write(self, site: Site) -> list[str]:
        """Build each dated pool alongside its article, including a static card list."""
        paths = []
        for pool in self.pools:
            articles = [site.entries[i] for i in pool["articles"] if i in site.entries]
            if not articles:
                continue
            day = articles[0].day
            if day is None or any(article.day != day for article in articles):
                raise ValueError(f"Invalid publication date for {pool['draftid']}")
            if pool["draftid"] != f"sealeddeck_{day:%Y%m%d}":
                raise ValueError(f"Wrong sealed pool for {articles[0].path}")
            quantities = _quantities(pool)
            if missing := quantities.keys() - self.catalogue.keys():
                raise ValueError(f"Unknown card IDs: {sorted(missing)}")
            # The builder deals copies in pack order before sorting the columns.
            order = (
                list(chain.from_iterable(pool["packs"]))
                if "packs" in pool
                else list(quantities.elements())
            )
            cards = sorted(
                (self.catalogue[i] for i in quantities),
                key=lambda c: (c["set"], c["number"]),
            )
            path = f"/sealed-deck-builder/{day.isoformat()}"
            site.page(
                path,
                render_page(
                    "sealed-deck.html",
                    f"{pool['name']} Sealed Deck Builder: {day.day} {day:%B %Y}",
                    path,
                    script="/assets/sealed-deck/builder.js",
                    article=articles[0],
                    forum=pool.get("forum"),
                    decks=pool.get("decks", []),
                    cards=cards,
                    order=order,
                    quantities=quantities,
                    lands=_LANDS,
                    mana_file=_mana_file,
                    cost_symbols=_COST_SYMBOL.findall,
                ),
            )
            paths.append(path)
        return paths
