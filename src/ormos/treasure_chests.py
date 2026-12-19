"""Index the marked rows in Treasure Chest lists and their announcements."""

import json
import re
from collections.abc import Collection
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

from .content import Document
from .paths import site_file, write_new

_ROW = re.compile(r"((?:news-(\d{4}-\d\d-\d\d)-)?b\d+)-(header|\d+)")


class _Tables(HTMLParser):
    def __init__(self, document: Document) -> None:
        super().__init__()
        self.document = document
        self.in_column = document.column_slug == "treasure-chests"
        self.announcements: set[str] = set()
        self.tables: list[dict] = []
        self.heading = (
            "Curated card list" if self.in_column and document.day else document.title
        )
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
                    "Magic Online Treasure Chests: "
                )
                kind = "changes" if "change" in self.heading.casefold() else "lists"
            self.tables.append(
                {
                    "url": url,
                    "date": news or self.document.published,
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
        if tag == "a" and self.in_column:
            href = dict(attrs).get("href") or ""
            if href.startswith("/en/articles/magiconline/"):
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


def write_table_index(output: Path, documents: Collection[Document]) -> None:
    """Use the same rendered cells and anchors that readers see in the articles."""
    column = [d for d in documents if d.column_slug == "treasure-chests"]
    if not column:
        return
    tables: list[dict] = []
    linked: set[str] = set()

    def index(document: Document) -> None:
        parser = _Tables(document)
        parser.feed(site_file(output, document.path).read_text(encoding="utf-8"))
        parser.close()
        tables.extend(parser.tables)
        linked.update(parser.announcements)

    for document in column:
        index(document)
    for document in documents:
        if document.path in linked:
            index(document)
    tables.sort(key=lambda t: (t["type"] == "news", t["date"], t["url"].split("#")[0]))
    write_new(
        output / "assets/treasure-chests/tables.json",
        json.dumps(tables, ensure_ascii=False, separators=(",", ":")) + "\n",
    )
