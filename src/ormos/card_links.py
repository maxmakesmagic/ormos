"""Resolve archived card-name links through the local Scryfall catalogue."""

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from unicodedata import combining, normalize
from urllib.parse import parse_qsl, urlencode, urlsplit

from .paths import read_json_lines

CARD_PREVIEW_SCRIPT = "card-preview.js"
_GATHERER_DETAILS = "/pages/card/details.aspx"
_GATHERER_LOOKUP = "/gathererlookup.asp"
_GATHERER_SEARCH = "/pages/search/default.aspx"
_SEARCH_TERMS = re.compile(r"(?:\s*\[[^\[\]]+\])+\s*")
_TERM = re.compile(r"\[([^\[\]]+)\]")
_BRACKETED_AMPERSAND = re.compile(r"(%5b|\[)&(?=%5d|\])", re.IGNORECASE)
_SPLIT_SEPARATOR = re.compile(r"\s*/{1,2}\s*")
_AUTO_CARD = "/magic/autocard.asp"
_PRINTING_FIELDS = {
    "multiverseid",
    "printedid",
    "set",
    "setname",
    "language",
    "lang",
    "collector_number",
}


def name_key(name: str) -> str:
    """Match card names across spacing, case, and equivalent Unicode forms."""
    return " ".join(normalize("NFC", name).split()).casefold()


def _alias_key(name: str) -> str:
    folded = "".join(
        char for char in normalize("NFD", name_key(name)) if not combining(char)
    )
    folded = " ".join(
        folded.replace("æ", "ae").replace("œ", "oe").replace("+", " ").split()
    )
    return _SPLIT_SEPARATOR.sub(" // ", folded)


def _word_key(name: str) -> str:
    words = re.sub(r"['’]s\b", "", _alias_key(name))
    return " ".join(re.findall(r"[^\W_]+", words))


@dataclass(frozen=True, slots=True)
class GathererName:
    """Keep the name and the original search terms when a link uses both."""

    name: str
    terms: tuple[str, ...] = ()


@lru_cache(maxsize=32_768)
def _gatherer_name(url: str) -> GathererName | None:
    try:
        parts = urlsplit(url)
        if (
            parts.scheme not in {"http", "https"}
            or parts.username is not None
            or parts.port not in {None, 80 if parts.scheme == "http" else 443}
        ):
            return None
        host = parts.hostname or ""
        path = parts.path.lower().rstrip("/")
        gatherer = host == "gatherer.wizards.com"
        legacy = (gatherer and path == _GATHERER_LOOKUP) or (
            (host == "wizards.com" or host.endswith(".wizards.com"))
            and path == _AUTO_CARD
        )
        search = gatherer and path == _GATHERER_SEARCH
        if not (legacy or search or (gatherer and path == _GATHERER_DETAILS)):
            return None
        query = parts.query
        if search:
            query = _BRACKETED_AMPERSAND.sub(r"\g<1>%26", query)
        fields = [
            (key.lower(), value) for key, value in parse_qsl(query, errors="strict")
        ]
    except ValueError:
        return None
    if any(key in _PRINTING_FIELDS for key, _ in fields):
        return None
    names = [
        value for key, value in fields if key == "name" or legacy and key == "card"
    ]
    if len(names) != 1:
        return None
    name = " ".join(names[0].split())
    if search:
        if len(fields) != 1:
            return None
        if _SEARCH_TERMS.fullmatch(name):
            terms = tuple(_TERM.findall(name))
            return GathererName(" ".join(terms), terms)
        if "[" in name or "]" in name:
            return None
    if legacy:
        name = name.replace("_", " ").replace("[", "'").replace("]", "&")
    name = " ".join(name.split())
    return GathererName(name) if name else None


@dataclass(frozen=True, slots=True)
class CardLink:
    """Store the current destination and optional preview for a named card."""

    name: str
    href: str
    image: str = ""


@dataclass(frozen=True, slots=True)
class CardLinks:
    """Look up card previews without requesting the Scryfall API during a build."""

    catalogue: dict[str, CardLink]
    aliases: dict[str, CardLink | None]
    term_matches: dict[str, CardLink | None]

    @classmethod
    def read(cls, data: Path) -> "CardLinks":
        """Load default images and destinations from the checked-in catalogue."""
        path = data / "scryfall-cards.jsonl"
        catalogue = {}
        if path.is_file():
            for row in read_json_lines(path):
                card = CardLink(row["name"], row["href"], row.get("image", ""))
                key = name_key(card.name)
                if (
                    not key
                    or key in catalogue
                    or not card.href.startswith("https://scryfall.com/card/")
                    or card.image
                    and not card.image.startswith("https://cards.scryfall.io/")
                ):
                    msg = f"Invalid or duplicate Scryfall catalogue entry for {card.name!r}"
                    raise ValueError(msg)
                catalogue[key] = card
        aliases: dict[str, CardLink | None] = {}
        term_matches: dict[str, CardLink | None] = {}
        for card in catalogue.values():
            alias = _alias_key(card.name)
            aliases[alias] = card if alias not in aliases else None
            key = _word_key(card.name)
            term_matches[key] = card if key not in term_matches else None
        return cls(catalogue, aliases, term_matches)

    def destination(self, url: str) -> CardLink | None:
        """Resolve a named Gatherer address or link to an exact Scryfall search."""
        named = _gatherer_name(url)
        if named is None:
            return None
        if card := self.catalogue.get(name_key(named.name)):
            return card
        if card := self.aliases.get(_alias_key(named.name)):
            return card
        if named.terms:
            if card := self.term_matches.get(_word_key(named.name)):
                return card
            # A name search with several terms can match more than one card.
            expression = " ".join(f"name:{_quote(term)}" for term in named.terms)
        else:
            expression = "!" + _quote(named.name)
        query = urlencode({"q": expression})
        return CardLink(named.name, f"https://scryfall.com/search?{query}")


def _quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
