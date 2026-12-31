"""Resolve legacy column links using each article's recorded Wizards sources."""

import re
from pathlib import Path

from .content import ArticleSource
from .paths import component, read_json_lines

# Wizards served the same selector through both publishing systems. Keep
# language suffixes, RSS variants and download queries out of this match.
_ARTICLE = re.compile(
    r"https?://(?:(?:www|archive)\.)?wizards\.com/"
    r"(?:default\.asp|magic/magazine/article\.aspx)\?x=mtgcom/([^/]+)/(home|[0-9]+)",
    re.IGNORECASE,
)
_NODE = re.compile(
    r"(?:https?://web\.archive\.org/web/[0-9]{14}/)?https?://magic\.wizards\.com/en/node/[0-9]+"
)
_ENDPOINTS = (
    "www.wizards.com/default.asp",
    "www.wizards.com/Magic/Magazine/Article.aspx",
    "archive.wizards.com/default.asp",
    "archive.wizards.com/Default.asp",
    "archive.wizards.com/Magic/Magazine/Article.aspx",
    "archive.wizards.com/magic/magazine/Article.aspx",
    "archive.wizards.com/magic/magazine/article.aspx",
)


def column_urls(content: Path, data: Path) -> dict[str, str]:
    """Index recorded articles and listings for the columns in the archive map."""
    mapping = data / "column-links.jsonl"
    if not mapping.is_file():
        return {}

    selectors: dict[str, str] = {}
    links: dict[str, str] = {}

    def add_selector(selector: str, path: str) -> None:
        if selectors.setdefault(selector, path) != path:
            raise ValueError(f"Conflicting column selector: {selector}")

    for row in read_json_lines(mapping):
        slug = component(row["column_slug"])
        archive_name = component(row["archive_name"])
        prefix = component(row.get("selector", slug))
        for source in sorted((content / "en/articles" / slug).glob("*/*.md")):
            article = ArticleSource.read(source, content).document
            if article.lang != "en" or article.column_slug != slug:
                continue
            add_selector(f"columnarchive&column={archive_name}", article.column_route())
            for url in article.source_urls:
                if _NODE.fullmatch(url):
                    # Never infer an undated alias from a dated replay.
                    if links.setdefault(url, article.path) != article.path:
                        raise ValueError(f"Conflicting column URL: {url}")
                elif (match := _ARTICLE.fullmatch(url)) and match[1] == prefix:
                    add_selector(f"{prefix}/{match[2]}", article.path)

    for selector, target in selectors.items():
        for endpoint in _ENDPOINTS:
            for scheme in ("http", "https"):
                links[f"{scheme}://{endpoint}?x=mtgcom/{selector}"] = target
    return links
