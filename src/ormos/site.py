"""Generate archive navigation pages and redirects."""

import json
import re
from collections import defaultdict
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass, replace
from dataclasses import field as dataclass_field
from datetime import date
from pathlib import Path
from typing import Any, Literal

from .card_links import CardLinks
from .content import (
    Document,
    flash_marker_ids,
    linked_flash_ids,
    render_body,
    render_content_page,
    web_url,
)
from .editions import browse_rows
from .flash import FlashItem, FlashLibrary, FlashReferences
from .html import (
    FLASH_ROUTE,
    MEDIA_ROUTE,
    MINISITES_ROUTE,
    PODCAST_ROUTE,
    SETS_ROUTE,
    SITE_NAME,
    VIDEO_ROUTE,
    render_page,
    render_template,
)
from .media_links import MediaLinks
from .media_search import MediaSearchRecord
from .paths import (
    FileDigest,
    component,
    read_json_lines,
    route,
    site_file,
    write_html,
    write_new,
)
from .podcasts import PodcastLibrary
from .profiles import AuthorProfile
from .videos import VideoLibrary

PAGE_SIZE = 200
# Googlebot counts response headers against its 2 MB uncompressed fetch limit.
# Reserve Cloudflare's full 128 KiB header allowance.
MAX_DIRECTORY_BYTES = 2_000_000 - 128 * 1024
CountedLink = tuple[str, str, int]


def publication_order(entry: Document) -> tuple[bool, str]:
    """Sort documents from earliest to latest, with undated documents last."""
    key = entry.publication_key
    return not key, key


def _row_count(records: list[Document]) -> int:
    """Count each work once within this directory entry."""
    return len(browse_rows(records)[0])


def _page_path(path: str, index: int) -> str:
    return path if index == 1 else f"{path}/page/{index}"


def _numbered_page_links(
    path: str, current: int, pages: int
) -> list[tuple[int, str] | None]:
    """Return numbered links with gaps where a long run of pages is omitted."""
    if pages <= 7:
        return [(number, _page_path(path, number)) for number in range(1, pages + 1)]

    nearby = range(max(1, current - 2), min(pages, current + 2) + 1)
    links: list[tuple[int, str] | None] = []
    previous = 0
    for number in sorted({1, pages, *nearby}):
        if number - previous == 2:
            links.append((number - 1, _page_path(path, number - 1)))
        elif number - previous > 2:
            links.append(None)
        links.append((number, _page_path(path, number)))
        previous = number
    return links


EVENT_TYPES = {
    "leagues": "Leagues",
    "preliminaries": "Preliminaries",
    "challenges": "Challenges",
    "showcases": "Showcases",
    "daily-events": "Daily events",
    "premier-events": "Premier events",
    "qualifiers": "Qualifiers",
    "pro-tours": "Pro Tours",
    "players-tours": "Players Tours",
    "grand-prix": "Grand Prix",
    "trials": "Grand Prix Trials",
    "world-championships": "World Championships",
    "world-magic-cups": "World Magic Cups",
    "regional-championships": "Regional Championships",
    "nationals": "National Championships",
    "mythic-championships": "Mythic Championships",
    "championships": "Other championships",
    "opens": "Opens",
    "other": "Other events",
}
EVENT_RULES = tuple(
    (kind, re.compile(rf"\b(?:{pattern})\b"))
    for kind, pattern in (
        ("showcases", "showcases?"),
        ("qualifiers", "qualifiers?|ptq|pptq|champ qual"),
        ("preliminaries", "preliminar(?:y|ies)|prelims?"),
        ("leagues", "leagues?"),
        ("challenges", "challenges?"),
        ("daily-events", "daily"),
        ("premier-events", "premier"),
        ("world-championships", "world championships?|worlds"),
        ("world-magic-cups", "world magic cups?"),
        ("regional-championships", "regional championships?|regionals"),
        ("nationals", "national championships?|nationals"),
        ("pro-tours", "pro tours?"),
        ("players-tours", "players tours?"),
        ("trials", "grand prix trials?"),
        ("grand-prix", "grand prix"),
        ("mythic-championships", "mythic championships?"),
        ("championships", "championships?|mocs"),
        ("opens", "opens?"),
    )
)
LEGACY_EVENT_RULES = tuple(
    (kind, re.compile(pattern))
    for kind, pattern in (
        ("grand-prix", r"gp[a-z][a-z0-9]{1,}(?: [a-z0-9]+)?"),
        ("pro-tours", r"pt(?!q|tq)[a-z][a-z0-9]{1,}(?: [a-z0-9]+)?"),
        ("world-championships", r"worlds(?: ?\d{2,4})?"),
        ("nationals", r"[a-z]{2}nat(?:\d{2,4})?(?:[a-z]{2})?"),
    )
)
EVENT_FORMATS = {
    "alchemy": "Alchemy",
    "block": "Block Constructed",
    "brawl": "Brawl",
    "commander": "Commander",
    "draft": "Draft",
    "explorer": "Explorer",
    "historic": "Historic",
    "legacy": "Legacy",
    "limited": "Limited",
    "modern": "Modern",
    "pauper": "Pauper",
    "pioneer": "Pioneer",
    "sealed": "Sealed",
    "standard": "Standard",
    "vintage": "Vintage",
}
EVENT_FORMAT = re.compile(
    rf"^(?:team )?({'|'.join(EVENT_FORMATS)})\b(?! horizons\b| masters\b)"
)
EVENT_NAME_PREFIX = re.compile(
    r"^(?:(?:19|20)\d{2}(?: \d{1,2} \d{1,2})? |magic online |mtgo |competitive |friendly )+"
)
FORMATTED_EVENT_TYPES = {
    "leagues",
    "preliminaries",
    "challenges",
    "showcases",
    "daily-events",
    "premier-events",
    "opens",
}


def event_evidence(value: str, *, code: bool = False) -> tuple[str | None, str | None]:
    """Find an event type and game format in a title or event code."""
    name = EVENT_NAME_PREFIX.sub(
        "", re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()
    )
    match = EVENT_FORMAT.match(name)
    format_slug = match[1] if match else None
    if code:
        kind = next((kind for kind, rule in EVENT_RULES if rule.search(name)), None)
        legacy = next(
            (kind for kind, rule in LEGACY_EVENT_RULES if rule.fullmatch(name)), None
        )
        return kind or legacy, format_slug

    if match:
        name = re.sub(
            r"^(?:constructed |1 v 1 |festival |[a-z0-9]+ block )+",
            "",
            name[match.end() :].lstrip(),
        )
    for kind, rule in EVENT_RULES:
        if rule.match(name) and (format_slug or kind not in FORMATTED_EVENT_TYPES):
            return kind, format_slug
    return None, format_slug


def classify_event(code: str, records: list[Document]) -> tuple[str, str | None]:
    """Classify an event by its code and the titles of its documents."""
    kind, format_slug = event_evidence(code, code=True)
    if kind and format_slug:
        return kind, format_slug
    title_evidence = {event_evidence(record.title) for record in records}
    if not kind:
        title_kinds = {candidate for candidate, _ in title_evidence if candidate}
        if len(title_kinds) == 1:
            kind = title_kinds.pop()
    if not format_slug:
        formats = {
            candidate
            for title_kind, candidate in title_evidence
            if title_kind == kind and candidate
        }
        if len(formats) == 1:
            format_slug = formats.pop()
    return kind or "other", format_slug


@dataclass(frozen=True, slots=True)
class Redirect:
    """A source path, its canonical destination, and the reason for the move."""

    path: str
    target: str
    kind: str


@dataclass(slots=True)
class Contributions:
    """Keep the two roles separate even when someone translates their own work."""

    written: list[Document] = dataclass_field(default_factory=list)
    translations: list[Document] = dataclass_field(default_factory=list)

    def page_rows(self, start: int, end: int) -> dict[str, list[Document]]:
        """Keep the writing and translation tables separate across a page break."""
        offset = len(self.written)
        return {
            "written": self.written[start:end],
            "translations": self.translations[
                max(0, start - offset) : max(0, end - offset)
            ],
        }


class Site:
    """Track the pages and redirects written to one site directory."""

    def __init__(
        self,
        output: Path,
        event_names: Mapping[str, str] | None = None,
        author_profiles: Mapping[str, AuthorProfile] | None = None,
        flash: FlashReferences | None = None,
    ):
        """Start with an empty page registry for the output directory."""
        self.output = output
        self.event_names = dict(event_names or {})
        self.author_profiles = dict(author_profiles or {})
        self.entries: dict[str, Document] = {}
        self.html_digests: dict[str, FileDigest] = {}
        self.site_pages: list[Document] = []
        self.standalone_urls: dict[str, str] = {}
        self.search_targets: dict[str, tuple[str, str]] = {}
        self.flash = flash
        self.flash_pages: defaultdict[str, list[tuple[str, str]]] = defaultdict(list)
        self.paths: set[str] = set()
        self.redirects: dict[str, Redirect] = {}

    def _record_path(self, path: str) -> None:
        if path in self.paths:
            raise ValueError(f"Multiple pages use {path}")
        self.paths.add(path)

    def page(self, path: str, html: str) -> None:
        """Register the page path and write its HTML file."""
        path = route(path)
        self._record_path(path)
        self.html_digests[path] = write_html(site_file(self.output, path), html)

    def content_page(
        self,
        template: str,
        title: str,
        path: str,
        markdown: str,
        media: MediaLinks,
        cards: CardLinks,
        *,
        source_path: str = "",
        search_article: str = "",
        **context: Any,
    ) -> None:
        """Render a set or standalone page and record its links to Flash players."""
        body = media.rewrite(
            render_body(markdown), cards=cards, page=source_path or path
        )
        embeds: tuple[FlashItem, ...] = ()
        if self.flash and (markers := flash_marker_ids(body)):
            embeds = self.flash.matches("", (), marker_ids=markers)
        html = render_content_page(
            template, title, path, body, embeds=embeds, **context
        )
        self.page(path, html)
        if article := search_article or source_path:
            # An article can appear on more than one set page. Index it once.
            self.search_targets.setdefault(article, (path, title))
        else:
            self.site_pages.append(
                Document.read(
                    {
                        "id": "site" + path.replace("/", "-"),
                        "kind": "site",
                        "path": path,
                        "title": title,
                    }
                )
            )
        for item_id in linked_flash_ids(html):
            self.flash_pages[item_id].append((path, title))

    def search_documents(self) -> list[Document]:
        """Keep each article's publication data and search exclusion on its set page."""
        documents = []
        targets = self.search_targets.copy()
        for document in self.entries.values():
            if target := targets.pop(document.path, None):
                path, title = target
                document = replace(document, path=path, title=title)
            documents.append(document)
        if targets:
            raise ValueError(f"Unknown search articles: {sorted(targets)}")
        documents.extend(self.site_pages)
        return documents

    def standalone_pages(
        self, directory: Path, media: MediaLinks, cards: CardLinks
    ) -> list[tuple[str, str]]:
        """Render each minisite and its feature pages. List only the front pages."""
        links = []
        # A menu and its feature directory share a name, even inside another site.
        pages = sorted(directory.rglob("*.md"))
        menus = {
            page.with_suffix(""): [page]
            for page in pages
            if page.parent == directory or page.with_suffix("").is_dir()
        }
        # A folder without its own menu belongs to the nearest enclosing minisite.
        for page in pages:
            if page.with_suffix("") in menus:
                continue
            for parent in page.parents:
                if parent in menus:
                    menus[parent].append(page)
                    break

        for features, site_pages in menus.items():
            root = site_pages[0]
            relative = features.relative_to(directory)
            path = route(f"/{relative.as_posix()}")
            css = root.with_suffix(".css")
            stylesheet = ""
            if css.is_file():
                destination = Path("assets/sites") / css.relative_to(directory)
                write_new(self.output / destination, css.read_text(encoding="utf-8"))
                stylesheet = f"/{destination.as_posix()}"

            scripts = {}
            for module in sorted(features.glob("*.js")):
                destination = Path("assets/sites") / relative / component(module.name)
                write_new(self.output / destination, module.read_text(encoding="utf-8"))
                scripts[module.stem] = f"/{destination.as_posix()}"

            targets = set()
            for source in site_pages:
                heading, _, markdown = source.read_text(encoding="utf-8").partition(
                    "\n"
                )
                title = heading.removeprefix("# ").strip()
                if not heading.startswith("# ") or not title:
                    raise ValueError(
                        f"Expected a Markdown title on the first line of {source}"
                    )
                if source == root:
                    links.append((path, title))
                    target = path
                    slug = "index"
                else:
                    slug = source.relative_to(features).with_suffix("").as_posix()
                    # A section index stays in this minisite and uses its folder URL.
                    target = route(f"{path}/{slug.removesuffix('/index')}")
                targets.add(target)
                self.content_page(
                    "standalone.html",
                    title,
                    target,
                    markdown,
                    media,
                    cards,
                    stylesheet=stylesheet,
                    script=scripts.get(slug, ""),
                )
            sources = features / "sources.jsonl"
            if sources.is_file():
                for row in read_json_lines(sources):
                    target = row["path"]
                    if target.partition("#")[0] not in targets:
                        raise ValueError(
                            f"Unknown minisite page in {sources}: {target}"
                        )
                    for url in (row["url"], row["wayback_url"]):
                        if (
                            not web_url(url)
                            or self.standalone_urls.setdefault(url, target) != target
                        ):
                            raise ValueError(
                                f"Invalid or conflicting minisite URL: {url}"
                            )
        return links

    def add_document(self, document: Document) -> None:
        """Register a document after its page is written."""
        if document.id in self.entries:
            raise ValueError(f"Duplicate document ID {document.id}")
        self._record_path(document.path)
        self.entries[document.id] = document

    def _listing_pages(
        self,
        path: str,
        title: str,
        template: str,
        count: int,
        select: Callable[[int, int], dict[str, Any]],
        *,
        page_size: int | None = None,
        **context: Any,
    ) -> int:
        """Keep a directory together unless its complete HTML exceeds the limit."""
        size = page_size or max(1, count)
        while True:
            pages = max(1, (count + size - 1) // size)
            rendered = {}
            for index in range(1, pages + 1):
                page = _page_path(path, index)
                start = (index - 1) * size
                html = render_page(
                    template,
                    title if index == 1 else f"{title} (page {index})",
                    page,
                    heading=title,
                    index=index,
                    pages=pages,
                    page_links=_numbered_page_links(path, index, pages)
                    if pages > 1
                    else (),
                    previous=_page_path(path, index - 1) if index > 1 else "",
                    next_page=_page_path(path, index + 1) if index < pages else "",
                    **select(start, start + size),
                    **context,
                )
                if len(html.encode("utf-8")) > MAX_DIRECTORY_BYTES:
                    if size == 1:
                        raise ValueError(
                            f"Directory row exceeds the HTML limit: {page}"
                        )
                    # Retry with fewer rows. Page links and row lengths vary, so
                    # measure every finished page before publishing any of them.
                    size = (size + 1) // 2
                    break
                rendered[page] = html
            else:
                for page, html in rendered.items():
                    self.page(page, html)
                return pages

    def entries_page(
        self,
        path: str,
        title: str,
        entries: list[Document],
        *,
        lang: str = "en",
        table_column: Literal["author", "column"] | None = None,
        history_series: str = "",
        formats: Sequence[CountedLink] = (),
        event_labels: Mapping[str, str] | None = None,
    ) -> int:
        """Sort documents in place, write their pages, and return the page count."""
        # Stable path ordering breaks ties between documents with the same publication day.
        entries.sort(key=lambda entry: entry.path)
        first_seen = bool(history_series) and any(entry.history for entry in entries)
        if first_seen:
            entries.sort(key=lambda entry: entry.history_day or date.max)
        elif table_column:
            entries.sort(key=publication_order)
        else:
            entries.sort(
                key=lambda entry: (
                    entry.publication_key if entry.duelist_issue else entry.published
                ),
                reverse=True,
            )
        entries, editions = browse_rows(entries)
        return self._listing_pages(
            path,
            title,
            "entries.html",
            len(entries),
            lambda start, end: {
                "records": entries[start:end],
                "formats": formats if start == 0 else (),
            },
            page_size=None if table_column else PAGE_SIZE,
            lang=lang,
            script="/assets/column-sort.js" if table_column and entries else "",
            editions=editions,
            event_labels=event_labels,
            table_column=table_column,
            history_series=history_series,
            first_seen=first_seen,
        )

    def groups_page(
        self,
        path: str,
        title: str,
        groups: list[CountedLink],
        *,
        lang: str = "en",
        column_directory: bool = False,
    ) -> None:
        """Write a directory page with links and document counts for each group."""
        self._listing_pages(
            path,
            title,
            "directory.html",
            len(groups),
            lambda start, end: {"groups": groups[start:end]},
            lang=lang,
            column_directory=column_directory,
        )

    def column_pages(
        self, slug: str, title: str, records: list[Document]
    ) -> list[tuple[str, CountedLink]]:
        """Write pages for a column and return its entries in each language directory."""
        global_path = f"/columns/{slug}"
        history_series = (
            slug if any(entry.history_series == slug for entry in records) else ""
        )
        localized = defaultdict(list)
        for entry in records:
            path = entry.column_route()
            if path != global_path:
                localized[(entry.lang, path)].append(entry)

        self.entries_page(
            global_path,
            title,
            records,
            table_column="author",
            history_series=history_series,
        )

        choices = []
        for (lang, path), language_records in localized.items():
            self.entries_page(
                path,
                title,
                language_records,
                lang=lang,
                table_column="author",
                history_series=history_series,
            )
            choices.append((lang, (path, title, _row_count(language_records))))
        return choices

    def column_navigation(self, columns: dict[str, list[Document]]) -> None:
        """Write column pages and the directories that link to them."""
        names = {
            slug: min(records, key=lambda entry: entry.path).column
            for slug, records in columns.items()
        }
        slugs = sorted(names, key=lambda slug: (names[slug].casefold(), slug))
        self.groups_page(
            "/columns",
            "Columns",
            [
                (f"/columns/{slug}", names[slug], _row_count(columns[slug]))
                for slug in slugs
            ],
            column_directory=True,
        )
        language_columns = defaultdict(list)
        for slug in slugs:
            for lang, choice in self.column_pages(slug, names[slug], columns[slug]):
                language_columns[lang].append(choice)
        for lang, groups in language_columns.items():
            self.groups_page(
                f"/{lang}/articles",
                "Columns",
                sorted(groups, key=lambda row: (row[1].casefold(), row[0])),
                lang=lang,
                column_directory=True,
            )

    def article_navigation(self, articles: list[Document]) -> None:
        """Write the Articles landing page and the full chronological list."""
        all_path = "/articles/all"
        self.entries_page(all_path, "All articles", articles)
        self.page(
            "/articles",
            render_page(
                "articles.html",
                "Articles",
                "/articles",
                all_path=all_path,
                count=_row_count(articles),
            ),
        )

    @staticmethod
    def _grouped_rows(records: list[Document]) -> list[Document]:
        """Group associated pages under the introduction when it is listed."""
        associated_paths = {
            path for record in records for path in record.associated_paths
        }
        return [
            record
            for record in records
            if record.associated_pages
            or record.associated_aliases
            or record.path not in associated_paths
        ]

    def event_navigation(
        self,
        events: list[Document],
        *,
        has_decks: bool = False,
        has_videos: bool = False,
    ) -> None:
        """Write event directories by name, type, and game format."""
        event_groups = defaultdict(list)
        event_types: defaultdict[str, defaultdict[str | None, list[Document]]] = (
            defaultdict(lambda: defaultdict(list))
        )
        for event in events:
            if group := event.event_group():
                event_groups[group].append(event)
            else:
                kind, format_slug = classify_event("", [event])
                event_types[kind][format_slug].append(event)

        event_choices = []
        event_labels = {}
        for group, records in sorted(
            event_groups.items(), key=lambda item: item[0].split("/")[3:], reverse=True
        ):
            _, lang, _, _, code = group.split("/")
            kind, format_slug = classify_event(code, records)
            event_types[kind][format_slug].extend(records)
            title = self.event_names.get(code, code.replace("-", " "))
            first = records[0]
            if (
                len(records) == 1
                and code not in self.event_names
                and (day := first.day)
                and code == f"{first.path.rsplit('/', 1)[-1]}-{day}"
            ):
                # The listing already shows the name and date of this event.
                title = f"{first.title} · {day}"
            else:
                event_labels[group] = title
            self.entries_page(group, title, records, lang=lang)
            label = title if lang == "en" else f"{title} · {lang}"
            event_choices.append((group, label, _row_count(records)))
        if event_choices:
            self.groups_page("/events/by-event", "Browse by event", event_choices)

        sections = []
        for kind, title in EVENT_TYPES.items():
            buckets = event_types.get(kind)
            if not buckets:
                continue
            path = f"/events/by-type/{kind}"
            records = [entry for bucket in buckets.values() for entry in bucket]
            formats: list[CountedLink] = []
            if any(buckets):
                for format_slug in sorted(
                    buckets, key=lambda value: (value is None, value or "")
                ):
                    format_title = EVENT_FORMATS.get(
                        format_slug or "", "Format not recorded"
                    )
                    format_path = f"{path}/{format_slug or 'unknown-format'}"
                    matches = buckets[format_slug]
                    self.entries_page(
                        format_path,
                        f"{format_title} · {title}",
                        matches,
                        event_labels=event_labels,
                    )
                    formats.append((format_path, format_title, _row_count(matches)))
            self.entries_page(
                path, title, records, formats=formats, event_labels=event_labels
            )
            sections.append((path, title, _row_count(records), formats))

        links = [("/events/all", "All event documents")]
        if event_choices:
            links.append(("/events/by-event", "Browse by event name"))
        if has_decks:
            links.append(("/decks", "Decks"))
        if has_videos:
            links.append((VIDEO_ROUTE, "Videos"))
        self.page(
            "/events",
            render_page(
                "events.html", "Events", "/events", links=links, sections=sections
            ),
        )
        pages = self.entries_page(
            "/events/all", "All event documents", events, event_labels=event_labels
        )
        for index in range(2, pages + 1):
            self.redirect(
                f"/events/page/{index}",
                f"/events/all/page/{index}",
                "events-pagination",
            )

    def author_navigation(self, records: list[Document]) -> int:
        """Link each contributor to their global and language-specific profiles."""
        profiles: defaultdict[tuple[str, str], Contributions] = defaultdict(
            Contributions
        )
        names: dict[str, str] = {}
        for entry in records:
            for person in dict.fromkeys(entry.authors):
                names.setdefault(person.slug, person.name)
                profiles["", person.slug].written.append(entry)
                profiles[entry.lang, person.slug].written.append(entry)
            for person in dict.fromkeys(entry.translated_by):
                names.setdefault(person.slug, person.name)
                profiles["", person.slug].translations.append(entry)
                profiles[entry.lang, person.slug].translations.append(entry)

        directory = []
        for (lang, slug), profile in profiles.items():
            path = f"/{lang}/authors/{slug}" if lang else f"/authors/{slug}"
            written, written_editions = browse_rows(self._grouped_rows(profile.written))
            translations, translated_editions = browse_rows(
                self._grouped_rows(profile.translations)
            )
            if not lang:
                count = _row_count(
                    list({d.id: d for d in written + translations}.values())
                )
                directory.append((path, names[slug], count))
            written.sort(key=publication_order)
            translations.sort(key=publication_order)
            self._listing_pages(
                path,
                names[slug],
                "author.html",
                len(written) + len(translations),
                Contributions(written, translations).page_rows,
                lang=lang or "en",
                script="/assets/column-sort.js",
                profile=self.author_profiles.get(slug),
                both_roles=bool(written and translations),
                written_editions=written_editions,
                translated_editions=translated_editions,
            )

        directory.sort(key=lambda row: (row[1].casefold(), row[0]))
        self.groups_page("/authors", "Authors", directory)
        return len(directory)

    def navigation(
        self,
        library: VideoLibrary,
        flash: FlashLibrary | None = None,
        podcasts: PodcastLibrary | None = None,
        *,
        minisites: Sequence[tuple[str, str]] = (),
        set_count: int = 0,
    ) -> None:
        """Write the home page and archive directories."""
        videos = library.videos
        columns = defaultdict(list)
        years = defaultdict(list)
        articles = []
        events = []
        decks = []
        records = sorted(self.entries.values(), key=lambda value: value.path)
        listed_paths = {entry.path for entry in self._grouped_rows(records)}
        for entry in records:
            if entry.kind == "event":
                events.append(entry)
            elif entry.kind.startswith("deck"):
                decks.append(entry)
            else:
                articles.append(entry)
            if publication_year := entry.year:
                years[str(publication_year)].append(entry)
            if entry.column_slug and entry.path in listed_paths:
                columns[entry.column_slug].append(entry)

        # A pre-existing article can also belong to a history. List the same
        # permalink in both columns without duplicating the search document.
        for entry in articles:
            if entry.history and entry.history.series != entry.column_slug:
                series = entry.history.series
                if series in columns:
                    columns[series].append(
                        replace(
                            entry, column_slug=series, column=columns[series][0].column
                        )
                    )

        self.article_navigation(articles)
        self.event_navigation(events, has_decks=bool(decks), has_videos=bool(videos))
        if decks:
            self.entries_page("/decks", "Decks", decks)

        author_count = self.author_navigation(records)
        self.column_navigation(columns)

        self.groups_page(
            "/years",
            "Years",
            [
                (f"/years/{year}", year, _row_count(records))
                for year, records in sorted(years.items(), reverse=True)
            ],
        )
        for year, year_records in years.items():
            self.entries_page(f"/years/{year}", year, year_records)

        choices = [
            ("/articles", "Articles", _row_count(articles)),
            ("/columns", "Columns", len(columns)),
            ("/authors", "Authors", author_count),
            ("/years", "Years", len(years)),
            ("/events", "Events", _row_count(events)),
        ]
        if decks:
            choices.append(("/decks", "Decks", _row_count(decks)))
        media: list[CountedLink] = []
        if videos:
            library.write(self)
            media.append((VIDEO_ROUTE, "Videos", len(videos)))
        if flash and flash.items:
            flash.write_pages(self)
            media.append((FLASH_ROUTE, "Flash", len(flash.items)))
        if podcasts and podcasts.episodes:
            podcasts.write(self)
            media.append((PODCAST_ROUTE, "Podcasts", len(podcasts.episodes)))
        self.groups_page(MEDIA_ROUTE, "Media", media)
        if media:
            choices.append((MEDIA_ROUTE, "Media", sum(count for _, _, count in media)))
        self.page(
            MINISITES_ROUTE,
            render_page(
                "minisites.html", "Minisites", MINISITES_ROUTE, links=minisites
            ),
        )
        if set_count:
            choices.append((SETS_ROUTE, "Sets", set_count))
        if minisites:
            choices.append((MINISITES_ROUTE, "Minisites", len(minisites)))
        self.groups_page("/", SITE_NAME, choices)
        # Story directories already have permanent IDs. Set pages backed by
        # articles are likewise represented by the original article.
        sites = {path for path, _ in minisites} - listed_paths
        sites.update(
            page.path
            for page in self.site_pages
            if page.path.rpartition("/")[0] == SETS_ROUTE
            or page.path.endswith("/minisite")
        )
        self.random_page(
            [
                article.id
                for article in articles
                if article.path in listed_paths and article.in_random
            ],
            sites,
        )

    def random_page(self, article_ids: list[str], sites: set[str]) -> None:
        """Keep permanent IDs in small files and use direct links for minisites."""
        groups: defaultdict[str, list[str]] = defaultdict(list)
        for article_id in article_ids:
            groups[article_id[0]].append(article_id)
        if sites:
            groups["sites"].extend(sites)
        for prefix, items in groups.items():
            write_new(
                self.output / "assets" / "random-articles" / f"{prefix}.json",
                json.dumps(sorted(items), separators=(",", ":")),
            )
        self.page(
            "/random",
            render_page(
                "random-article.html",
                "Random page",
                "/random",
                script="/assets/random-article.js" if groups else "",
                groups={prefix: len(items) for prefix, items in groups.items()},
            ),
        )

    def search_navigation(
        self, media_records: Sequence[MediaSearchRecord] = ()
    ) -> None:
        """Write localized search filters after the archive redirects are available."""
        aliases: defaultdict[tuple[str, str], list[str]] = defaultdict(list)
        directories = {"/authors": "author", "/columns": "column"}
        for redirect in self.redirects.values():
            directory, _, old = redirect.path.rpartition("/")
            target, _, current = redirect.target.rpartition("/")
            if directory in directories and directory == target:
                aliases[directories[directory], current].append(old)

        options: defaultdict[str, dict[tuple[str, str], tuple[str, set[str]]]]
        options = defaultdict(dict)

        def add_options(
            lang: str, fields: dict[str, dict[str, str]], *scopes: str
        ) -> None:
            for field, values in fields.items():
                for value, label in values.items():
                    _, available = options[lang].setdefault(
                        (field, value), (label, set())
                    )
                    available.update(scopes)

        for document in sorted(self.search_documents(), key=lambda entry: entry.path):
            if document.search_exclusion:
                continue
            scopes = (
                ("text", "article", "titles")
                if document.in_title_search
                else ("text", "article")
            )
            add_options(document.lang.lower(), document.search_filters, *scopes)
        for record in media_records:
            add_options(record.language, record.search_filters, "text", record.kind)

        # Keep typeahead local. Only offer links to published directory pages.
        suggestions = {}
        for fields in options.values():
            for (field, slug), (label, _) in fields.items():
                if field in {"author", "column"}:
                    target = f"/{field}s/{slug}"
                    if target in self.paths:
                        suggestions[target] = label
        write_new(
            self.output / "assets/search-suggestions.json",
            json.dumps(suggestions, ensure_ascii=False, sort_keys=True),
        )

        transcript_languages = {record.language for record in media_records}
        languages = {component(entry.lang).lower() for entry in self.entries.values()}
        search_pages = {
            lang: ("/search" if lang == "en" else f"/search/{lang}")
            for lang in sorted(languages | transcript_languages | {"en"})
        }
        for language, path in search_pages.items():
            filter_options = []
            for name, label in (
                ("column", "Column"),
                ("author", "Author"),
                ("year", "Publication year"),
                ("event", "Video event"),
            ):
                choices = [
                    (value, text, " ".join(sorted(scopes)), aliases.get((field, value)))
                    for (field, value), (text, scopes) in options[language].items()
                    if field == name
                ]
                if name == "year":
                    choices.sort(
                        key=lambda choice: int(choice[0]) if choice[0].isdigit() else 0,
                        reverse=True,
                    )
                else:
                    choices.sort(key=lambda choice: (choice[1].casefold(), choice[0]))
                if choices:
                    filter_options.append((name, label, choices))
            self.page(
                path,
                render_page(
                    "search.html",
                    "Search",
                    path,
                    lang=language,
                    script="/assets/search.js",
                    has_transcripts=bool(transcript_languages),
                    transcript_only_languages=transcript_languages - languages,
                    search_pages=search_pages,
                    filter_options=filter_options,
                ),
            )

    def redirect(self, source: str, target: str, kind: str) -> None:
        """Write a redirect page to an existing canonical destination."""
        source = route(source)
        target = route(target)
        if source == target:
            return
        previous = self.redirects.get(source)
        if previous:
            if previous.target != target:
                raise ValueError(
                    f"Conflicting redirect targets for {source}: {previous.target} and {target}"
                )
            return
        if target not in self.paths or target in self.redirects:
            raise ValueError(
                f"Redirect {source} needs a canonical destination, got {target}"
            )
        if source in self.paths:
            raise ValueError(f"Redirect {source} conflicts with a site page")
        self.page(source, render_template("redirect.html", target=target))
        self.redirects[source] = Redirect(source, target, kind)

    def write_redirects(self, path: Path) -> None:
        """Write the redirect table as JSON lines in source path order."""
        with path.open("w", encoding="utf-8", newline="\n") as stream:
            for source in sorted(self.redirects):
                stream.write(
                    json.dumps(asdict(self.redirects[source]), ensure_ascii=False)
                    + "\n"
                )
