"""Resolve historical links to the story minisites before rendering Markdown."""

from pathlib import Path
from urllib.parse import urlsplit

from .content import ArticleSource


def story_urls(content: Path) -> dict[str, str]:
    """Index only restored pages, including their Drupal nodes and old slugs."""
    links: dict[str, str] = {}
    for source in sorted((content / "story").rglob("*.md")):
        document = ArticleSource.read(source).document
        paths = {document.path.lstrip("/")}
        for url in document.source_urls:
            parts = urlsplit(url)
            if parts.hostname == "magic.wizards.com":
                paths.add(parts.path.removeprefix("/en/").lstrip("/"))
        for path in paths:
            for origin in ("http://magic.wizards.com", "https://magic.wizards.com"):
                for language in ("", "/en"):
                    url = f"{origin}{language}/{path}"
                    if links.setdefault(url, document.path) != document.path:
                        raise ValueError(f"Conflicting story URL: {url}")
    return links
