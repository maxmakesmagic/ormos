"""Read archived Markdown documents and render their public pages."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace
from datetime import date
from html import escape, unescape
from pathlib import Path
from typing import TYPE_CHECKING, Any
from urllib.parse import urlsplit

import cmarkgfm
import nh3
import yaml
from markupsafe import Markup

from .card_links import CARD_PREVIEW_SCRIPT
from .crossword import render_puzzle
from .html import (
    FLASH_ROUTE,
    HISTORIES,
    PUBLIC_ARCHIVE_ORIGIN,
    render_page,
    render_template,
)
from .media_links import MediaLinks
from .paths import FileDigest, component, route, site_file, write_html
from .sealed_decks import mark_unknown_decks

if TYPE_CHECKING:
    from collections.abc import Iterator

    from .card_links import CardLinks
    from .flash import FlashItem, FlashReferences

_FRONT_MATTER_START = "---\n"
_FRONT_MATTER_END = "\n---\n"
_MARKDOWN_BASE_URL = "https://github.com/maxmakesmagic/ormos/blob/main/content"
_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
_TITLE_BREAK = re.compile(r"<br\s*/?>", re.IGNORECASE)
_TITLE_ITALICS = re.compile(
    rf"<(?P<tag>i|em)>(?P<text>(?:[^<>]|{_TITLE_BREAK.pattern})+)</(?P=tag)>",
    re.IGNORECASE,
)
_UNKNOWN_PUBLICATION_DAYS = frozenset({date(1969, 12, 31), date(1970, 1, 1)})
_RAW_TABLE = re.compile(r"<table\b[^>]*>.*?</table\s*>", re.IGNORECASE | re.DOTALL)
_RAW_DECK = re.compile(r'<section class="archive-deck"[^>]*>.*?</section>', re.DOTALL)
_TABLE_INTERRUPTION = re.compile(r"\n[ \t]*\n")
_NESTED_EMAIL = re.compile(
    r'(<a\b[^>]*\sdata-archived-email="[^"]*"[^>]*>[^<]*)'
    r'<a href="mailto:[^"]*">([^<]*)</a>'
)
_EMAIL_RECIPIENT = re.compile(r'(<a\b[^>]*?\shref=")(?i:mailto:)[^"]*"')
_LISTING_COLUMNS = {
    "decks",
    "decks-of-the-week",
    "magic-online-results",
    "mtgo-standings",
}
_EVENT_LISTING = re.compile(
    r"\bstandings\b"
    r"|(?:\bround|\dround|\bopen|\bgrand prix)\b.*\b(?:pairings?|results?)\b"
    r"|finals? (?:pairings?|results?)\b"
    r"|\b(?:pairings?|results?)\b.*\bround\b"
    r"|^(?:pairings|results)$|\bdraft results$"
    r"|\b(?:player list|team list|team rosters?|draft pods|pods by table)\b"
    r"|^grand prix .+ byes$"
    r"|\btop \d+ (?:\w+ )*deck(?:s| ?lists?)$"
    r"|\b(?:daily|premier) #\d+",
    re.IGNORECASE,
)
_FLASH_MARKER = re.compile(
    rf'<p><img loading="lazy" decoding="async" src="{re.escape(FLASH_ROUTE)}/'
    r'([0-9a-f]{64})" alt="([^"]*)"(?: title="[^"]*")?></p>'
)
_FLASH_LINK = re.compile(r'<a\b[^>]*\bhref="([^"<>]*\.swf[^"<>]*)"', re.IGNORECASE)
_FLASH_PAGE_LINK = re.compile(
    rf'<a\b[^>]*\shref="(?:{re.escape(PUBLIC_ARCHIVE_ORIGIN)})?{re.escape(FLASH_ROUTE)}/'
    r'([0-9a-f]{64})/?(?:[?#][^"<>]*)?"'
)
ASSOCIATED_PAGES_SCRIPT = "associated-pages.js"
SAMPLE_HAND_SCRIPT = "sample-hand.js"
_BODY_CLEANER = nh3.Cleaner(
    tags={
        "a",
        "abbr",
        "audio",
        "b",
        "blockquote",
        "br",
        "caption",
        "code",
        "dd",
        "del",
        "details",
        "div",
        "dl",
        "dt",
        "em",
        "figcaption",
        "figure",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "hr",
        "i",
        "img",
        "li",
        "ol",
        "p",
        "pre",
        "s",
        "section",
        "small",
        "span",
        "strong",
        "sub",
        "summary",
        "sup",
        "table",
        "tbody",
        "td",
        "tfoot",
        "th",
        "thead",
        "tr",
        "u",
        "ul",
        "video",
    },
    clean_content_tags={"script", "style", "iframe", "object", "svg", "template"},
    attributes={
        "*": {"id", "lang"},
        "a": {
            "data-coords",
            "data-hide",
            "data-random-branch",
            "data-show",
            "download",
            "href",
            "name",
            "title",
        },
        "abbr": {"title"},
        "audio": {"aria-label", "controls", "src"},
        "details": {"name"},
        "div": {"data-deck-main"},
        "img": {"src", "alt", "title", "width", "height"},
        "li": {"data-quantity"},
        "ol": {"start"},
        "section": {"data-deck", "data-draws"},
        "span": {"data-coords", "data-list-label"},
        "td": {"colspan", "rowspan"},
        "th": {"colspan", "rowspan", "scope"},
        "video": {"aria-label", "controls", "playsinline", "poster", "src", "width"},
    },
    tag_attribute_values={
        "a": {"class": {"archive-deck-card-name", "youtube-video"}},
        "audio": {"preload": {"none", "metadata"}},
        "details": {"class": {"picture-puzzle", "reveal"}},
        "div": {
            "data-reveal": {"open", "closed"},
            "class": {
                "archive-image-links",
                "archive-note",
                "archive-profile",
                "archive-portraits",
                "archive-section-links",
                "archive-tabs",
                "archive-wallpaper",
                "archive-deck-group",
                "archive-deck-groups",
                "archive-deck-extra",
                "archive-deck-lists",
                "archive-deck-main",
                "archive-deck-section",
                "drop-cap",
                "illustrated-story",
                "image-map-pair",
                "image-reveals",
                "random-pages",
                "story-art",
            },
        },
        "figure": {
            "class": {
                "archive-banner",
                "archive-card-image-tiles",
                "archive-missing-image-left",
                "archive-missing-image-right",
                "card-frame",
            },
            "data-border": {"white", "silver"},
            "data-size": {"small"},
        },
        "img": {"class": {"archive-float-left", "archive-float-right"}},
        "p": {"class": {"archive-deck-subtitle", "drop-cap"}},
        "section": {"class": {"archive-deck", "crossword", "acrostic"}},
        "span": {"class": {"archive-deck-quantity", "image-map"}},
        "td": {"align": {"left", "center", "right"}},
        "th": {"align": {"left", "center", "right"}},
        "tr": {"class": {"illustrated-row"}},
        "video": {"preload": {"none", "metadata"}},
    },
    url_schemes={"https", "http", "mailto"},
    link_rel=None,
)


def _plain_title(value: str) -> str:
    text = _TITLE_ITALICS.sub(lambda match: _TITLE_BREAK.sub(" ", match["text"]), value)
    return " ".join(text.split()) if text != value else text


def publication_day(value: str | None) -> date | None:
    """Return the publication date if the archive records a known day."""
    if not value:
        return None
    try:
        day = date.fromisoformat(value[:10])
    except ValueError:
        return None
    return None if day in _UNKNOWN_PUBLICATION_DAYS else day


def read_page(file: Path) -> tuple[dict, str]:
    """Read the YAML header and Markdown body of a minisite page."""
    text = file.read_text(encoding="utf-8")
    header, boundary, body = text.removeprefix("---\n").partition("\n---\n")
    if not text.startswith("---\n") or not boundary:
        raise ValueError(f"Missing page metadata in {file}")
    return yaml.safe_load(header), body


def web_url(value: str) -> bool:
    """Return whether the URL uses HTTP or HTTPS and names a host."""
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.hostname)
    except ValueError:
        return False


def render_body(markdown: str) -> str:
    """Convert Markdown to sanitized HTML for an archive page."""
    # Blank lines end a CommonMark raw HTML block. Keep them from splitting tables.
    markdown = _RAW_TABLE.sub(
        lambda match: _TABLE_INTERRUPTION.sub("\n", match[0]), markdown
    )
    html = cmarkgfm.github_flavored_markdown_to_html(
        markdown,
        options=cmarkgfm.Options.CMARK_OPT_UNSAFE,
    )
    # GFM can link an address inside an existing HTML anchor. Unwrap that
    # inner link before the sanitizer splits the two anchors into siblings.
    if "data-archived-email" in html:
        html = _NESTED_EMAIL.sub(r"\1\2", html)
    clean = _BODY_CLEANER.clean(html)
    # Keep old contacts out of drafts, including addresses GFM linked on its own.
    if "mailto:" in clean.lower():
        clean = _EMAIL_RECIPIENT.sub(r'\1mailto:"', clean)
    # Adjust the converted markup before inserting it into the page template.
    clean = clean.replace("<img ", '<img loading="lazy" decoding="async" ')
    return clean.replace(
        "<table>",
        '<div class="table-scroll" tabindex="0" role="region" aria-label="Table"><table>',
    ).replace("</table>", "</table></div>")


def render_content_page(
    template: str,
    title: str,
    path: str,
    body: str,
    *,
    sortable: bool = True,
    embeds: tuple[FlashItem, ...] = (),
    **context: Any,
) -> str:
    """Use the same controls for article, set and standalone page content."""
    body = body.replace(
        '<div class="archive-note">',
        '<div class="archive-note" role="note" data-pagefind-ignore>'
        "<strong>Archivist:</strong> ",
    ).replace(
        '<figure class="archive-missing-image-',
        '<figure data-pagefind-ignore class="archive-missing-image-',
    )
    puzzle = ""
    for kind in ("crossword", "acrostic"):
        if f'<section class="{kind}">' in body:
            puzzle = kind
            body = render_puzzle(body, kind)
            break
    body, extra = _place_flash(body, embeds)
    return render_page(
        template,
        title,
        path,
        body=Markup(body),
        puzzle=puzzle,
        card_script=f"/assets/{CARD_PREVIEW_SCRIPT}"
        if 'data-card-image="' in body
        else "",
        sample_hand_script=f"/assets/{SAMPLE_HAND_SCRIPT}"
        if 'data-deck="' in body
        else "",
        flash_after_body=Markup(extra),
        media_player="<video " in body or "<audio " in body,
        youtube_player='class="youtube-video"' in body,
        flash_player=bool(embeds),
        flash_puzzle=any(item.image_digest for item in embeds),
        table_sort=sortable and "<table" in body,
        **context,
    )


def flash_marker_ids(body: str) -> tuple[str, ...]:
    """Find explicit Flash embeds in the order they appear."""
    return tuple(marker[1] for marker in _FLASH_MARKER.finditer(body))


def linked_flash_ids(html: str) -> tuple[str, ...]:
    """Find direct player links once per page, including links in SVG menus."""
    if FLASH_ROUTE not in html:
        return ()
    return tuple(dict.fromkeys(_FLASH_PAGE_LINK.findall(html)))


def _place_flash(body: str, items: tuple[FlashItem, ...]) -> tuple[str, str]:
    movies = {item.id: item for item in items}
    placed: set[str] = set()

    def player_at_marker(marker: re.Match[str]) -> str:
        item = movies.get(marker[1])
        label = unescape(marker[2])
        if item is None:
            return f"<p>{escape(label or 'Flash animation unavailable')}</p>"
        placed.add(item.id)
        return render_template(
            "flash-player.html", item=item, embedded=True, label=label
        )

    body = _FLASH_MARKER.sub(player_at_marker, body)
    players = "".join(
        render_template("flash-player.html", item=item, embedded=True)
        for item in items
        if item.id not in placed
    )
    return body, players


@dataclass(frozen=True, slots=True)
class Person:
    """Store a contributor's profile and optional original credit."""

    slug: str
    name: str
    byline: str = ""

    @classmethod
    def read(cls, credit: dict[str, Any]) -> Person:
        """Read an author or translator from the article header."""
        return cls(
            component(credit["slug"]),
            str(credit["name"]),
            str(credit.get("byline") or ""),
        )

    @property
    def credited_name(self) -> str:
        """Return the archived credit when the article records one."""
        return self.byline or self.name


@dataclass(frozen=True, slots=True)
class AssociatedPage:
    """Name one linked article part and its alternate captures."""

    path: str
    label: str = ""
    aliases: tuple[str, ...] = ()
    fragment: str = ""

    @classmethod
    def read(cls, value: str | dict[str, Any]) -> AssociatedPage:
        """Accept the path-only form used for randomized links."""
        if isinstance(value, str):
            return cls(route(value))
        fragment = value.get("fragment")
        return cls(
            route(value["path"]),
            str(value["label"]),
            tuple(route(path) for path in value.get("aliases") or ()),
            component(fragment) if fragment else "",
        )

    @property
    def href(self) -> str:
        """Link to the part's page or position within a complete article."""
        return f"{self.path}#{self.fragment}" if self.fragment else self.path


@dataclass(frozen=True, slots=True)
class Reprint:
    """Link a reprint to the original publication noted by the publisher."""

    path: str
    published: date

    @classmethod
    def read(cls, data: dict[str, Any]) -> Reprint:
        """Read the original article route and publication date."""
        published = publication_day(str(data["published"]))
        if published is None:
            msg = "A reprint needs a known original publication date"
            raise ValueError(msg)
        return cls(route(data["path"]), published)


@dataclass(frozen=True, slots=True)
class HistoryVersion:
    """Keep the date we first saw a revision separate from its publication date."""

    series: str
    first_seen: date
    effective: date | None

    @classmethod
    def read(cls, data: dict[str, Any]) -> HistoryVersion:
        """Read the first capture and any stated effective date."""
        return cls(
            component(data["series"]),
            date.fromisoformat(str(data["first_seen"])),
            date.fromisoformat(str(data["effective"]))
            if data.get("effective")
            else None,
        )


@dataclass(frozen=True, slots=True)
class Document:
    """Store the metadata for an archived page."""

    id: str
    kind: str
    lang: str
    path: str
    title: str
    published: str
    column_slug: str
    column: str
    authors: tuple[Person, ...]
    translated_by: tuple[Person, ...] = ()
    flash_ids: tuple[str, ...] = ()
    associated_pages: tuple[AssociatedPage, ...] = ()
    associated_aliases: tuple[str, ...] = ()
    reprint_of: Reprint | None = None
    display_title: str = ""
    source_urls: tuple[str, ...] = ()
    presentation_date: date | None = None
    display_byline: str = ""
    byline_prefix: str = "By"
    search_exclusion: str = ""
    history: HistoryVersion | None = None
    duelist_issue: int | None = None
    duelist_page: int | None = None
    duelist_online: bool = False
    encyclopedia_slug: str = ""
    translation_of: str = ""
    has_article_body: bool = True

    @classmethod
    def read(cls, metadata: dict[str, Any]) -> Document:
        """Read page metadata with its resolved public route."""
        column_slug = metadata.get("column_slug")
        exclusion = metadata.get("search_exclusion", "")
        if "search_exclusion" in metadata and (
            not isinstance(exclusion, str) or not exclusion.strip()
        ):
            raise ValueError(f"Expected a search exclusion reason for {metadata['id']}")
        issue = metadata.get("duelist_issue")
        page = metadata.get("duelist_page")
        online = metadata.get("duelist_online", False)
        if not isinstance(online, bool) or (online and page is not None):
            raise ValueError(f"Invalid Duelist online feature on {metadata['path']}")
        if issue is not None or page is not None or online:
            if not isinstance(issue, int) or isinstance(issue, bool) or issue < 1:
                raise ValueError(f"Invalid Duelist issue on {metadata['path']}")
            if page is not None and (
                not isinstance(page, int) or isinstance(page, bool) or page < 1
            ):
                raise ValueError(f"Invalid Duelist page on {metadata['path']}")
        original_publication = metadata.get("reprint_of")
        presentation_date = metadata.get("presentation_date")
        archived_title = str(metadata.get("title") or metadata["id"])
        title = _plain_title(archived_title)
        display_title = str(metadata.get("display_title") or archived_title)
        if _plain_title(display_title) != title:
            msg = f"Display title text differs from title for {metadata['id']}"
            raise ValueError(msg)
        sources = (
            metadata.get("source"),
            metadata.get("archive_source"),
            *(metadata.get("sources") or ()),
            *({"url": url} for url in metadata.get("source_aliases", [])),
        )
        return cls(
            id=component(metadata["id"]),
            kind=component(metadata["kind"]),
            translation_of=component(metadata["translation_of"])
            if metadata.get("translation_of")
            else "",
            lang=component(str(metadata.get("lang") or "en")),
            path=route(metadata["path"]),
            title=title,
            published=str(metadata.get("published") or ""),
            column_slug=component(column_slug) if column_slug else "",
            column=str(metadata.get("column") or column_slug or ""),
            authors=tuple(Person.read(p) for p in metadata.get("authors") or ()),
            translated_by=tuple(
                Person.read(p) for p in metadata.get("translated_by") or ()
            ),
            associated_pages=tuple(
                AssociatedPage.read(value)
                for value in metadata.get("associated_pages") or ()
            ),
            associated_aliases=tuple(
                route(path) for path in metadata.get("associated_aliases") or ()
            ),
            reprint_of=Reprint.read(original_publication)
            if original_publication
            else None,
            display_title=display_title if display_title != title else "",
            display_byline=str(metadata.get("display_byline") or ""),
            byline_prefix=str(metadata.get("byline_prefix") or "By"),
            search_exclusion=exclusion.strip(),
            duelist_issue=issue,
            duelist_page=page,
            duelist_online=online,
            encyclopedia_slug=component(metadata["encyclopedia_slug"])
            if "encyclopedia_slug" in metadata
            else "",
            history=HistoryVersion.read(metadata["history"])
            if metadata.get("history")
            else None,
            source_urls=tuple(
                dict.fromkeys(
                    url
                    for source in sources
                    if isinstance(source, dict)
                    and isinstance(url := source.get("url"), str)
                    and url
                )
            ),
            presentation_date=date.fromisoformat(str(presentation_date))
            if presentation_date
            else None,
        )

    @property
    def original_id(self) -> str:
        """Keep a shared identity even when the original is absent from a list."""
        return self.translation_of or self.id

    @property
    def byline(self) -> str:
        """Keep the original wording when a joint credit names several authors."""
        return self.display_byline or ", ".join(
            person.credited_name for person in self.authors
        )

    def byline_parts(self) -> Iterator[tuple[str, str]]:
        """Link names in credit order and leave the text between them intact."""
        remaining = self.byline
        for author in self.authors:
            prefix, name, suffix = remaining.partition(author.credited_name)
            if not name:
                # A collective byline can omit names listed in the article itself.
                continue
            if prefix:
                yield prefix, ""
            yield name, author.slug
            remaining = suffix
        if remaining:
            yield remaining, ""

    @property
    def search_filters(self) -> dict[str, dict[str, str]]:
        """Return the search filter values and labels for this page."""
        year = str(self.year or "undated")
        filters = {
            "author": {person.slug: person.name for person in self.authors},
            "year": {year: "Undated" if year == "undated" else year},
        }
        if self.column_slug:
            filters["column"] = {self.column_slug: self.column}
        return filters

    @property
    def in_title_search(self) -> bool:
        """Include page titles in search, leaving event and deck lists to full text."""
        return self.kind in {"article", "story", "site"}

    @property
    def in_random(self) -> bool:
        """Skip tournament records filed as articles, even in editorial columns."""
        return (
            self.kind in {"article", "story"}
            and not self.search_exclusion
            and self.has_article_body
            and self.column_slug not in _LISTING_COLUMNS
            and not self.column_slug.endswith("-top-8-decklists")
            and not _EVENT_LISTING.search(self.title)
        )

    @property
    def rendered_title(self) -> Markup:
        """Escape title text and retain italics and line breaks within italic spans."""
        if not self.display_title:
            return Markup(escape(self.title))
        parts = []
        start = 0
        for match in _TITLE_ITALICS.finditer(self.display_title):
            parts.append(escape(self.display_title[start : match.start()]))
            tag = match["tag"].lower()
            text = "<br>".join(map(escape, _TITLE_BREAK.split(match["text"])))
            parts.append(f"<{tag}>{text}</{tag}>")
            start = match.end()
        parts.append(escape(self.display_title[start:]))
        return Markup("".join(parts))

    @property
    def associated_paths(self) -> set[str]:
        """Return the paths that belong to this article in listings."""
        paths = set(self.associated_aliases)
        for page in self.associated_pages:
            paths.add(page.path)
            paths.update(page.aliases)
        return paths

    @property
    def day(self) -> date | None:
        """Return the publication day if it is known."""
        return publication_day(self.published)

    @property
    def year(self) -> int | None:
        """A magazine cover can establish a year without an exact publication day."""
        if self.duelist_issue and re.fullmatch(r"[1-9][0-9]{3}", self.published):
            return int(self.published)
        return day.year if (day := self.day) else None

    @property
    def publication_key(self) -> str:
        """Sort issues in numerical order within their year."""
        if self.duelist_issue:
            return f"{self.published}-issue-{self.duelist_issue:03}"
        return day.isoformat() if (day := self.day) else ""

    @property
    def history_series(self) -> str:
        """Include guides and manually linked lists as well as dated revisions."""
        if self.history:
            return self.history.series
        return self.column_slug if self.column_slug in HISTORIES else ""

    @property
    def history_day(self) -> date | None:
        """Order versions by capture date and keep printed dates on the articles."""
        return self.history.first_seen if self.history else self.day

    def column_route(self) -> str:
        """Return the localized column path for an article's canonical route."""
        parts = self.path.split("/")
        if len(parts) == 6 and parts[1:3] == [self.lang, "articles"]:
            return f"/{self.lang}/articles/{self.column_slug}"
        return f"/columns/{self.column_slug}"

    def event_group(self) -> str:
        """Return the parent path of an event page, if it belongs to one."""
        pieces = self.path.split("/")
        if self.kind == "event" and len(pieces) == 6 and pieces[2] == "events":
            return self.path.rpartition("/")[0]
        return ""


def _has_article_body(markdown: str, title: str) -> bool:
    """Skip placeholders and lists with no accompanying article in Random."""
    body = markdown.strip()
    if body == title or re.fullmatch(r"/\S+", body):
        return False
    # Keep photo galleries laid out in tables and articles that discuss decks.
    if body.endswith(("</table>", "</section>")) and "<img" not in body:
        body = _RAW_DECK.sub("", _RAW_TABLE.sub("", body))
    # Some Sideboard captures identify the round only in the opening headings.
    for paragraph in body.split("\n\n"):
        text = paragraph.strip()
        if not text or text == "* * *" or text.startswith("[Complete coverage of "):
            continue
        if not text.startswith("#"):
            return True
        if _EVENT_LISTING.search(" ".join(text.lstrip("# ").split())):
            return False
    return False


@dataclass(frozen=True, slots=True)
class ArticleSource:
    """Store article Markdown, page metadata, and source links."""

    document: Document
    markdown: str
    wayback_url: str = ""
    event_code: str = ""
    description: str = ""
    image_url: str = ""
    source_url: str = ""
    capture_day: date | None = None
    supplemental_captures: tuple[str, ...] = ()

    @classmethod
    def read(cls, source: Path, content: Path) -> ArticleSource:
        """Read an archive page and derive its route relative to the content root."""
        text = source.read_text(encoding="utf-8")
        if not text.startswith(_FRONT_MATTER_START):
            raise ValueError(f"Missing YAML front matter in {source}")
        header, boundary, markdown = text[len(_FRONT_MATTER_START) :].partition(
            _FRONT_MATTER_END
        )
        if not boundary:
            raise ValueError(f"Unclosed YAML front matter in {source}")
        try:
            metadata = yaml.load(header, Loader=_YAML_LOADER)
        except yaml.YAMLError as error:
            raise ValueError(f"Invalid YAML front matter in {source}") from error
        # A malformed YAML value is an archive data error.
        if not isinstance(metadata, dict):
            raise ValueError(  # noqa: TRY004
                f"Expected YAML front matter to be a mapping in {source}"
            )
        if "path" in metadata:
            raise ValueError(f"Remove the top-level path from {source}")
        metadata["path"] = "/" + source.relative_to(content).with_suffix("").as_posix()
        archive_source = metadata.get("source") or metadata.get("archive_source") or {}
        if not isinstance(archive_source, dict):
            raise ValueError(  # noqa: TRY004
                f"Expected the archive source to be a mapping in {source}"
            )
        description = metadata.get("description")
        image_url = metadata.get("image")
        document = Document.read(metadata)
        if (
            document.kind == "article"
            and document.in_random
            and not _has_article_body(markdown, document.title)
        ):
            document = replace(document, has_article_body=False)
        return cls(
            document,
            markdown,
            wayback_url=str(archive_source.get("wayback_url") or ""),
            event_code=str(metadata.get("event_code") or ""),
            description=description.strip() if isinstance(description, str) else "",
            image_url=image_url.strip() if isinstance(image_url, str) else "",
            source_url=str(archive_source.get("url") or ""),
            capture_day=publication_day(str(archive_source.get("captured_at") or ""))
            if metadata["kind"] == "story"
            else None,
            supplemental_captures=tuple(
                item["wayback_url"]
                for item in metadata.get("supplemental_sources") or ()
                if isinstance(item, dict) and item.get("wayback_url")
            ),
        )

    def render(
        self, *, body: str | None = None, embeds: tuple[FlashItem, ...] = ()
    ) -> str:
        """Render the article page with its byline and source links."""
        document = self.document
        event_path = document.event_group() if not document.column_slug else ""
        event_label = (
            (self.event_code or event_path.rpartition("/")[2]).replace("_", " ")
            if event_path
            else ""
        )
        description = self.description
        if not description and document.authors:
            description = f"{document.byline_prefix} {document.byline}"
        if body is None:
            body = render_body(self.markdown)
        random_branches = tuple(
            page.path for page in document.associated_pages if not page.label
        )
        article_parts = tuple(page for page in document.associated_pages if page.label)
        return render_content_page(
            "article.html",
            document.title,
            document.path,
            lang=document.lang,
            document=document,
            day=document.day,
            capture_day=self.capture_day,
            embeds=embeds,
            event_path=event_path,
            event_label=event_label,
            # The Markdown filename under content/ mirrors the canonical route.
            markdown_url=f"{_MARKDOWN_BASE_URL}{document.path}.md",
            wayback_url=self.wayback_url if web_url(self.wayback_url) else "",
            description=description,
            image_url=self.image_url if web_url(self.image_url) else "",
            random_branches=random_branches,
            article_parts=article_parts,
            body=body,
            sortable=document.kind in {"article", "event"},
            script=f"/assets/{ASSOCIATED_PAGES_SCRIPT}"
            if random_branches or 'class="random-pages"' in body
            else "",
        )


def render_document(
    source: Path,
    content: Path,
    output: Path,
    *,
    flash: FlashReferences | None = None,
    media_links: MediaLinks | None = None,
    card_links: CardLinks | None = None,
    sealed_pools: dict[str, dict] | None = None,
) -> tuple[Document, FileDigest]:
    """Write the rendered page and return its metadata and HTML digest."""
    article = ArticleSource.read(source, content)
    document = article.document
    body = render_body(article.markdown)
    embeds: tuple[FlashItem, ...] = ()
    if flash is not None:
        linked = tuple(unescape(target) for target in _FLASH_LINK.findall(body))
        embeds = flash.matches(
            article.source_url,
            linked,
            marker_ids=flash_marker_ids(body),
        )
    if media_links is not None or card_links is not None:
        body = (media_links or MediaLinks(frozenset(), {})).rewrite(
            body,
            cards=card_links,
            page=document.path,
            article_id=document.id,
            citations=article.supplemental_captures,
        )
    body = mark_unknown_decks(
        body, document.title, sealed_pools.get(document.id) if sealed_pools else None
    )
    digest = write_html(
        site_file(output, document.path), article.render(body=body, embeds=embeds)
    )
    # A direct link creates a backlink without adding an embedded player.
    if flash is not None:
        ids = dict.fromkeys(item.id for item in embeds)
        for item_id in linked_flash_ids(body):
            if item_id in flash.items:
                ids[item_id] = None
        if ids:
            document = replace(document, flash_ids=tuple(ids))
    return document, digest
