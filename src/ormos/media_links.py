"""Mark unavailable recordings and substitute known recovered copies."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import SplitResult, urlencode, urlsplit

from .html import IMAGE_ORIGIN, MEDIA_ORIGIN
from .paths import read_json_lines, route

if TYPE_CHECKING:
    from .card_links import CardLink, CardLinks

MEDIA_NOT_FOUND_ROUTE = "/media-not-found"
MEDIA_NOT_FOUND_SCRIPT = "media-not-found.js"
_WARNING = (
    '<span class="missing-media-warning" aria-hidden="true">⚠</span>'
    '<span class="visually-hidden"> (Media not found)</span>'
)
_WIZARDS = re.compile(r"wizards\.com", re.IGNORECASE)
# Some 2002 deck buttons survive only as empty links, often three in a row.
_EMPTY_DECK_DOWNLOADS = re.compile(
    r"(?P<paragraph><p>(?:<strong>)?"
    rf'<a href="{re.escape(MEDIA_ORIGIN)}/[^"]+\.dec"></a>'
    r"(?:</strong>)?</p>)(?:\s*(?P=paragraph))*"
)
# Consume entire tags so angle brackets in quoted attributes stay inside them.
_HTML_TAG = re.compile(
    r"""<(?:(?P<link>/?a|img)(?=[\s/>])|/?[a-z])"""
    r"""[^"'<>]*(?:(?:"[^"]*"|'[^']*')[^"'<>]*)*>""",
    re.IGNORECASE,
)
_WAYBACK_SOURCE = re.compile(
    r"https?://web\.archive\.org/web/[0-9]{1,14}(?:[a-z]{1,8}_)?/(https?://.+)",
    re.IGNORECASE,
)
_TRAILING_SPACE = re.compile(r"(?:%20|[ \t])+\Z", re.IGNORECASE)
_DOWNLOAD_LABEL = re.compile(
    r"\s*(?:<(?:strong|em|b|i|span)\b[^>]*>\s*)*download\b", re.IGNORECASE
)
_UNSAFE_TARGET = re.compile(r"[\s\x00-\x1f\x7f\\#]")


def _wizards_url(url: object) -> SplitResult | None:
    if not isinstance(url, str):
        return None
    try:
        parts = urlsplit(url)
        host = parts.hostname or ""
        if (
            parts.scheme in {"http", "https"}
            and (host == "wizards.com" or host.endswith(".wizards.com"))
            and parts.username is None
            and parts.port in {None, 80 if parts.scheme == "http" else 443}
        ):
            return parts
    except ValueError:
        pass
    return None


def wizards_source(url: str) -> tuple[str, SplitResult] | None:
    """Get the original Wizards address from a direct link or Wayback replay."""
    address = url.partition("#")[0]
    if replay := _WAYBACK_SOURCE.fullmatch(address):
        address = replay[1]
    parts = _wizards_url(address)
    return (address, parts) if parts else None


def _recovery_key(parts: SplitResult) -> tuple[str, str, str]:
    host = parts.hostname or ""
    if host == "www.wizards.com":
        host = "wizards.com"
    return host, parts.path, parts.query


def _media_target(target: object, *, image: bool = False) -> str | None:
    if (
        not isinstance(target, str)
        or not target.startswith("https://")
        or _UNSAFE_TARGET.search(target)
    ):
        return None
    if image:
        return target if target.startswith(f"{IMAGE_ORIGIN}/") else None
    if target.startswith((f"{MEDIA_ORIGIN}/", "https://media.wizards.com/")):
        return target
    if (replay := _WAYBACK_SOURCE.fullmatch(target)) and _wizards_url(replay[1]):
        return target
    return None


def _gatherer_links(data: Path) -> dict[str, str]:
    """Read exact card and search URLs that a name lookup cannot recover."""
    path = data / "gatherer-links.jsonl"
    targets: dict[str, str] = {}
    if not path.is_file():
        return targets
    for row in read_json_lines(path):
        url, target = row["original_url"], row["target_url"]
        source = _wizards_url(url)
        if not source or source.hostname != "gatherer.wizards.com" or url in targets:
            raise ValueError(f"Invalid or duplicate Gatherer URL: {url!r}")
        if not target.startswith(
            (
                "https://gatherer.wizards.com/",
                "https://scryfall.com/search?",
                f"{MEDIA_ORIGIN}/",
            )
        ) or _UNSAFE_TARGET.search(target):
            raise ValueError(f"Invalid Gatherer destination: {target!r}")
        targets[url] = target
    return targets


@dataclass(frozen=True, slots=True)
class MediaLinks:
    """Keep link decisions for reviewed media addresses."""

    missing: frozenset[str]
    recovered: dict[tuple[str, str, str], str | None]

    page_urls: dict[str, str] = field(default_factory=dict)
    gatherer: dict[str, str] = field(default_factory=dict)
    inline_images: dict[str, dict[str, str]] = field(default_factory=dict)
    video_pages: dict[str, dict[str, str]] = field(default_factory=dict)
    require_direct_downloads: bool = False

    @classmethod
    def read(cls, data: Path, *, page_urls: dict[str, str] | None = None) -> MediaLinks:
        """Read media mappings and the list of unavailable addresses."""
        registry = data / "missing-media.jsonl"
        missing = set()
        if registry.is_file():
            for row in read_json_lines(registry):
                url = row.get("url")
                if _wizards_url(url) is None:
                    raise ValueError(f"Invalid missing media address: {url!r}")
                address = row["url"].partition("#")[0]
                if address in missing:
                    raise ValueError(f"Duplicate missing media address: {address!r}")
                missing.add(address)

        hosted: defaultdict[tuple[str, str, str], set[str]] = defaultdict(set)
        external: defaultdict[tuple[str, str, str], set[str]] = defaultdict(set)
        inline_images: dict[str, dict[str, str]] = {}
        mapping = data / "media-urls.jsonl"
        if mapping.is_file():
            for row in read_json_lines(mapping):
                image = row.get("kind") == "image"
                if image and "inline_on" in row:
                    # A name-only image URL can show a different printing on each page.
                    url = row["original_url"]
                    scan = _media_target(row["target_url"], image=True)
                    if not scan or not _wizards_url(url):
                        raise ValueError(f"Invalid inline image: {url!r}")
                    for page in row["inline_on"]:
                        copies_by_url = inline_images.setdefault(route(page), {})
                        if copies_by_url.setdefault(url, scan) != scan:
                            raise ValueError(f"Conflicting images for {url} on {page}")
                if (
                    not (image and row.get("download") is True)
                    and row.get("kind") != "media"
                ):
                    continue
                target = _media_target(row.get("target_url"), image=image)
                source = _wizards_url(row.get("original_url"))
                if source is not None and target is not None:
                    copies = (
                        hosted
                        if target.startswith((f"{MEDIA_ORIGIN}/", f"{IMAGE_ORIGIN}/"))
                        else external
                    )
                    copies[_recovery_key(source)].add(target)
        podcasts = data / "podcasts.json"
        if podcasts.is_file():
            explicit_keys = set(hosted)
            for row in json.loads(podcasts.read_bytes())["podcasts"]:
                target = _media_target(row["url"])
                if target is None or not target.startswith(f"{MEDIA_ORIGIN}/"):
                    continue
                for alias in row.get("original_urls", []):
                    if (source := _wizards_url(alias)) is not None and (
                        key := _recovery_key(source)
                    ) not in explicit_keys:
                        hosted[key].add(target)
        # Several copies suppress the warning without choosing a version.
        recovered = {
            key: next(iter(copies)) if len(copies) == 1 else None
            for key, copies in (external | hosted).items()
        }
        return cls(
            frozenset(missing),
            recovered,
            page_urls or {},
            _gatherer_links(data),
            inline_images,
        )

    def download_key(self, url: str) -> tuple[str, tuple[str, str, str]] | None:
        """Return the original address for warnings and the key for recovered files."""
        if (source := wizards_source(url)) is None:
            return None
        address, parts = source
        key = _recovery_key(parts)
        if address not in self.missing and key not in self.recovered:
            path, separator, query = address.partition("?")
            address = _TRAILING_SPACE.sub("", path) + separator + query
            key = (key[0], _TRAILING_SPACE.sub("", key[1]), key[2])
        return address, key

    def destination(self, url: str) -> tuple[str | None, bool]:
        """Return the replacement destination and whether a warning is needed."""
        # Match dated captures first. Wizards reused some addresses for later sets.
        if url in self.page_urls:
            return self.page_urls[url], False
        if (
            self.page_urls
            and (replay := _WAYBACK_SOURCE.fullmatch(url))
            and (target := self.page_urls.get(replay[1]))
        ):
            return target, False
        if (download := self.download_key(url)) is None:
            return None, False
        address, key = download
        if key in self.recovered:
            target = self.recovered[key]
            _, marker, fragment = url.partition("#")
            return (target + marker + fragment if target else None), False
        if address in self.missing:
            return f"{MEDIA_NOT_FOUND_ROUTE}?{urlencode({'url': url})}", True
        return None, False

    def resolve(
        self, url: str, cards: CardLinks | None, *, page: str = ""
    ) -> tuple[str | None, bool, CardLink | None]:
        """Resolve the same links in Markdown and illustrated menus."""
        replay = _WAYBACK_SOURCE.fullmatch(url)
        original = replay[1] if replay else url
        if target := self.gatherer.get(original):
            return target, False, None
        if cards and (card := cards.destination(original)):
            return card.href, False, card
        target, warn = self.destination(url)
        # Check the file before the renderer chooses a video page for it.
        if (
            self.require_direct_downloads
            and target
            and target.startswith((f"{MEDIA_ORIGIN}/", f"{IMAGE_ORIGIN}/"))
            and urlsplit(original).hostname != "gatherer.wizards.com"
        ):
            raise ValueError(f"{page}: replace {url} with {target} in Markdown")
        return target, warn, None

    def rewrite(
        self,
        body: str,
        *,
        cards: CardLinks | None = None,
        page: str = "",
        article_id: str = "",
        citations: tuple[str, ...] = (),
    ) -> str:
        """Replace reviewed links and Gatherer images without changing their labels."""
        videos = self.video_pages.get(article_id)
        if not (
            self.missing
            or self.recovered
            or self.page_urls
            or self.gatherer
            or self.inline_images
            or cards
            or videos
        ) or not (_WIZARDS.search(body) or (videos and MEDIA_ORIGIN in body)):
            return body
        return _ArchiveLinkRewriter(
            self, body, cards, page, videos, citations
        ).rewrite()


class _ArchiveLinkRewriter(HTMLParser):
    def __init__(
        self,
        links: MediaLinks,
        body: str,
        cards: CardLinks | None,
        page: str,
        videos: dict[str, str] | None,
        citations: tuple[str, ...],
    ) -> None:
        super().__init__(convert_charrefs=False)
        self.page = page
        self.images = links.inline_images.get(page)
        self.videos = videos
        self.citations = citations
        self.links = links
        self.cards = cards
        self.body = body
        self.tag_offset = 0
        self.edits: list[tuple[int, int, str]] = []
        self.warn = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attribute = "src" if tag == "img" else "href"
        attributes = dict(attrs)
        url = attributes.get(attribute)
        if not url:
            return
        if tag == "img":
            target = self.images.get(url) if self.images else None
            card = None
        else:
            # A citation identifies a specific capture, even when the original
            # Wizards URL now resolves to this same profile.
            if url in self.citations:
                return
            target, self.warn, card = self.links.resolve(
                url, self.cards, page=self.page
            )
            if self.videos and (video := self.videos.get(target or url)):
                label = self.tag_offset + len(self.get_starttag_text() or "")
                if "download" not in attributes and not _DOWNLOAD_LABEL.match(
                    self.body, label
                ):
                    target = video
        if target is None:
            return
        start = self.tag_offset
        opening = self.get_starttag_text()
        if opening is not None:
            markup = [
                f' {name}="{escape(target if name == attribute else (value or ""))}"'
                for name, value in attrs
            ]
            if card and card.image:
                markup.append(
                    f' data-card-name="{escape(card.name)}" data-card-image="{escape(card.image)}"'
                )
            self.edits.append(
                (start, start + len(opening), f"<{tag}{''.join(markup)}>")
            )

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self.warn:
            self.edits.append((self.tag_offset, self.tag_offset, _WARNING))
            self.warn = False

    def rewrite(self) -> str:
        for token in _HTML_TAG.finditer(self.body):
            link = token["link"]
            if not link or (link.startswith("/") and not self.warn):
                continue
            if link == "img" and not self.images:
                continue
            self.tag_offset = token.start()
            self.feed(token[0])
        self.close()

        output = []
        cursor = 0
        for start, end, value in self.edits:
            output += [self.body[cursor:start], value]
            cursor = end
        rendered = "".join([*output, self.body[cursor:]])
        if ".dec" not in rendered:
            return rendered
        return _EMPTY_DECK_DOWNLOADS.sub(
            lambda match: match["paragraph"].replace(
                "</a>", "Download Magic Online Deck File</a>"
            ),
            rendered,
        )
