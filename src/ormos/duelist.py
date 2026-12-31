"""Browse the Magic articles from The Duelist by issue or column."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .content import ArticleSource, read_page, web_url
from .html import IMAGE_ORIGIN

if TYPE_CHECKING:
    from pathlib import Path

    from .card_links import CardLinks
    from .content import Document
    from .media_links import MediaLinks
    from .site import Site

DIRECTORY = "/the-duelist"


@dataclass(frozen=True, slots=True)
class Issue:
    """Keep the date printed on the issue, including seasons and double months."""

    number: int
    date: str
    cover: str
    wayback_url: str
    contents: str

    @property
    def year(self) -> int:
        """Group issues by the year on the cover."""
        return int(self.date[-4:])

    @property
    def path(self) -> str:
        """Return the contents page for this issue."""
        return f"{DIRECTORY}/issue-{self.number}"


@dataclass(frozen=True, slots=True)
class Duelist:
    """The back issues Wizards listed online and their original addresses."""

    issues: list[Issue]
    urls: dict[str, str]
    wayback_url: str = ""
    introduction: str = ""

    @classmethod
    def read(cls, source: Path) -> Duelist:
        """Resolve links from set sites before the builder renders the articles."""
        directory = source / "sites/the-duelist"
        path = directory / "index.md"
        content = source / "content"
        articles = sorted((content / "en/articles").glob("duelist-*/*/*.md"))
        if not directory.exists() and not articles:
            return cls([], {})
        archive, introduction = read_page(path)
        issues: list[Issue] = []
        urls: dict[str, str] = {}

        def register(url: str, target: str) -> None:
            if not web_url(url) or urls.setdefault(url, target) != target:
                raise ValueError(f"Invalid or conflicting Duelist address: {url}")

        def add_page(row: dict, target: str) -> str:
            source = row["source"]
            for url in (source["url"], source["wayback_url"], *row.get("aliases", [])):
                register(url, target)
            return str(source["wayback_url"])

        capture = add_page(archive, DIRECTORY)
        files = sorted(
            directory.glob("issue-*.md"),
            key=lambda p: int(p.stem.removeprefix("issue-")),
        )
        if not files:
            raise ValueError("The Duelist directory contains no issues")
        for number, file in enumerate(files, 1):
            if file.stem != f"issue-{number}":
                raise ValueError(f"Missing Duelist issue {number}")
            row, contents = read_page(file)
            if not re.fullmatch(r"[A-Za-z/]+ [1-9][0-9]{3}", row["date"]):
                raise ValueError(f"Invalid cover date for The Duelist #{number}")
            cover = row.get("cover", "")
            if cover and not cover.startswith(f"{IMAGE_ORIGIN}/"):
                raise ValueError(f"Invalid cover for The Duelist #{number}")
            issue = Issue(
                number,
                row["date"],
                cover,
                add_page(row, f"{DIRECTORY}/issue-{number}"),
                contents,
            )
            for extra in row.get("supplemental_sources", []):
                register(extra["url"], issue.path)
                register(extra["wayback_url"], issue.path)
            issues.append(issue)

        for file in articles:
            article = ArticleSource.read(file, content).document
            if not article.duelist_issue:
                raise ValueError(f"Missing Duelist issue on {file}")
            for url in article.source_urls:
                register(url, article.path)
        return cls(issues, urls, capture, introduction)

    def write(self, site: Site, links: MediaLinks, cards: CardLinks) -> None:
        """Link to the regular articles so there is only one copy in search."""
        by_issue: dict[int, list[Document]] = defaultdict(list)
        columns = {}
        for article in site.entries.values():
            number = article.duelist_issue
            if number is None:
                continue
            if (
                not 1 <= number <= len(self.issues)
                or self.issues[number - 1].year != article.year
                or not article.column_slug.startswith("duelist-")
                or not article.column.startswith("The Duelist: ")
            ):
                raise ValueError(f"Incorrect Duelist issue or year on {article.path}")
            by_issue[number].append(article)
            columns[article.column_slug] = article.column.removeprefix("The Duelist: ")

        site.content_page(
            "duelist.html",
            "The Duelist",
            DIRECTORY,
            self.introduction,
            links,
            cards,
            issues=self.issues,
            columns=sorted(columns.items(), key=lambda item: item[1]),
            capture=self.wayback_url,
            current=None,
        )
        for index, issue in enumerate(self.issues):
            site.content_page(
                "duelist.html",
                f"The Duelist #{issue.number}",
                issue.path,
                issue.contents,
                links,
                cards,
                current=issue,
                capture=issue.wayback_url,
                articles=sorted(
                    by_issue[issue.number],
                    key=lambda doc: (doc.duelist_page or 999, doc.title),
                ),
                previous=self.issues[index - 1] if index else None,
                following=self.issues[index + 1]
                if index + 1 < len(self.issues)
                else None,
            )
