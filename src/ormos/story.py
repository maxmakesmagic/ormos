"""Resolve historical links to the story minisites before rendering Markdown."""

from pathlib import Path
from urllib.parse import urlsplit

from .content import ArticleSource

_PROFILE_DIRECTORIES = {"/story/planes", "/story/planeswalkers"}
_DRUPAL_ORIGINS = (
    "http://magic.wizards.com",
    "http://magic.wizards.com:80",
    "https://magic.wizards.com",
)


def story_urls(content: Path) -> dict[str, str]:
    """Index restored pages, including Drupal nodes and legacy Wizards selectors."""
    links: dict[str, str] = {}
    for source in sorted((content / "story").rglob("*.md")):
        document = ArticleSource.read(source, content).document
        paths = set()
        parent = document.path.rpartition("/")[0]
        if document.path in _PROFILE_DIRECTORIES or parent in _PROFILE_DIRECTORIES:
            paths.add(document.path.lstrip("/"))
        aliases = set()
        for url in document.source_urls:
            parts = urlsplit(url)
            if parts.hostname == "magic.wizards.com" and not parts.query:
                paths.add(parts.path.removeprefix("/en/").lstrip("/"))
            elif parts.hostname in {
                "www.wizards.com",
                "wizards.com",
                "archive.wizards.com",
            }:
                # Many pages share default.asp. Keep the complete query string.
                for scheme in ("http", "https"):
                    aliases.add(parts._replace(scheme=scheme).geturl())
        aliases.update(
            f"{origin}{language}/{path}"
            for path in paths
            for origin in _DRUPAL_ORIGINS
            for language in ("", "/en")
        )
        for url in aliases:
            if links.setdefault(url, document.path) != document.path:
                raise ValueError(f"Conflicting story URL: {url}")
    return links
