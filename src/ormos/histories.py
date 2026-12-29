"""Link versions and index the tables in Magic Online histories."""

import json
import re
from collections import Counter, defaultdict
from collections.abc import Collection
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

from .content import Document
from .html import HISTORIES, render_template
from .paths import FileDigest, site_file, write_html, write_new

_ROW = re.compile(r"((?:news-(\d{4}-\d\d-\d\d)-)?b\d+)-(header|\d+)")


class _Tables(HTMLParser):
    def __init__(self, document: Document, series: str) -> None:
        super().__init__()
        self.document = document
        self.in_column = document.history_series == series
        settings = HISTORIES.get(series, {})
        self.announcement_column = settings.get("announcement_column")
        self.announcements: set[str] = set()
        self.tables: list[dict] = []
        self.heading = document.title
        if self.in_column and document.history_day:
            self.heading = settings.get("table_heading", document.column)
        self.row: list[str] | None = None
        self.text: list[str] | None = None

    def start_row(self, block: str, news: str | None, number: str) -> None:
        url = f"{self.document.path}#{block}"
        if not self.tables or self.tables[-1]["url"] != url:
            if news:
                day = date.fromisoformat(news)
                label = f"{day:%B} {day.day}, {day.year}"
                kind = "news"
            else:
                label = self.document.title.removeprefix(
                    f"Magic Online {self.document.column}: "
                )
                kind = "changes" if "change" in self.heading.casefold() else "lists"
            self.tables.append(
                {
                    "url": url,
                    "date": news or str(self.document.history_day or ""),
                    "label": label,
                    "type": kind,
                    "heading": self.heading,
                    "header": number == "header",
                    "rows": [],
                }
            )
        table = self.tables[-1]
        rows = table["rows"]
        # The browser appends the row number to the URL when it shows a hit.
        expected = "header" if not rows and table["header"] else str(len(rows))
        if number != expected:
            raise ValueError(f"Expected {url}-{expected}, found {url}-{number}")
        self.row = []
        rows.append(self.row)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a" and self.in_column and self.announcement_column:
            href = dict(attrs).get("href") or ""
            if href.startswith(self.announcement_column):
                self.announcements.add(href.partition("#")[0])
        elif tag == "tr":
            match = _ROW.fullmatch(dict(attrs).get("id") or "")
            if match and (self.in_column or match[2]):
                self.start_row(match[1], match[2], match[3])
        elif self.in_column and tag in {"h2", "h3"}:
            # Older announcements mix prize tables and unrelated league schedules.
            # Their article title is a more reliable label than the preceding heading.
            self.text = []
        elif tag in {"th", "td"} and self.row is not None:
            self.text = []
        elif tag == "img" and self.text is not None:
            self.text.append(dict(attrs).get("alt") or "")
        elif tag == "br" and self.text is not None:
            self.text.append(" ")

    def handle_data(self, data: str) -> None:
        if self.text is not None:
            self.text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "tr":
            self.row = None
        elif tag in {"h2", "h3", "th", "td"} and self.text is not None:
            value = " ".join("".join(self.text).replace("\u200b", "").split())
            if self.row is None:
                self.heading = value
            else:
                self.row.append(value)
            self.text = None


class _Transcript(HTMLParser):
    """Read visible paragraphs and rows, excluding source notes and navigation."""

    def __init__(self) -> None:
        super().__init__()
        self.depth = 0
        self.lines: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "div" and (self.depth or dict(attrs).get("id") == "transcript"):
            self.depth += 1
        if not self.depth:
            return
        if tag == "img":
            self.text.append(dict(attrs).get("alt") or "")
        elif tag == "br":
            self.text.append(" ")

    def handle_data(self, data: str) -> None:
        if self.depth:
            self.text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if not self.depth:
            return
        if tag in ("td", "th"):
            self.text.append(" | ")
        if tag in ("p", "li", "tr", "div", "h1", "h2", "h3", "h4", "h5"):
            line = " ".join("".join(self.text).split()).removesuffix(" |")
            if line:
                self.lines.append(line)
            self.text.clear()
        if tag == "div":
            self.depth -= 1


def _link_versions(
    output: Path, versions: list[Document], html_digests: dict[str, FileDigest]
) -> None:
    """Compare adjacent captures after Markdown rendering, before search indexing."""
    versions.sort(key=lambda d: (d.history_day or date.max, d.path))
    previous: Counter[str] = Counter()
    for i, document in enumerate(versions):
        path = site_file(output, document.path)
        html = path.read_text(encoding="utf-8")
        parser = _Transcript()
        parser.feed(html)
        parser.close()
        marker = "<!--version-links-->"
        if html.count(marker) != 1 or not parser.lines:
            raise ValueError(f"Missing history markup in {document.path}")
        # Keep repeated entries, such as distinct illustrations of the same land.
        current = Counter(parser.lines)
        navigation = render_template(
            "history.html",
            document=document,
            guide=HISTORIES.get(document.history_series, {}).get("guide"),
            pack_contents='id="pack-contents"' in html,
            earlier=versions[i - 1] if i else None,
            later=versions[i + 1] if i + 1 < len(versions) else None,
            removed=list((previous - current).elements()),
            added=list((current - previous).elements()),
        )
        html_digests[document.path] = write_html(
            path, html.replace(marker, navigation), overwrite=True
        )
        previous = current


def write_histories(
    output: Path, documents: Collection[Document], html_digests: dict[str, FileDigest]
) -> None:
    """Index each history separately and compare only its timestamped revisions."""
    series: dict[str, list[Document]] = defaultdict(list)
    for document in documents:
        if slug := document.history_series:
            series[slug].append(document)

    for slug, members in series.items():
        _link_versions(output, [doc for doc in members if doc.history], html_digests)
        _write_table_index(output, slug, members, documents)


def _write_table_index(
    output: Path, slug: str, members: list[Document], documents: Collection[Document]
) -> None:
    tables: list[dict] = []
    linked: set[str] = set()

    def index(document: Document) -> None:
        parser = _Tables(document, slug)
        parser.feed(site_file(output, document.path).read_text(encoding="utf-8"))
        parser.close()
        tables.extend(parser.tables)
        linked.update(parser.announcements)

    for document in members:
        index(document)
    if linked:
        for document in documents:
            if document.path in linked:
                index(document)
    tables.sort(key=lambda t: (t["type"] == "news", t["date"], t["url"].split("#")[0]))
    write_new(
        output / f"assets/{slug}/tables.json",
        json.dumps(tables, ensure_ascii=False, separators=(",", ":")) + "\n",
    )
