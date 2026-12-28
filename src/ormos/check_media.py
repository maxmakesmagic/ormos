"""Compare Wizards downloads in Markdown with the archive's media records."""

from __future__ import annotations

import csv
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import unquote

from .content import read_page, render_body
from .media_links import MediaLinks

# On other Wizards hosts the original import only tracked these formats.
_MEDIA = {"avi", "m4a", "m4v", "mov", "mp3", "mp4", "mpeg", "pdf", "webm", "wmv", "zip"}
_MEDIA_HOST = "media.wizards.com"
_PAGES = {"asp", "aspx", "htm", "html"}
_OTHER = {
    "7z",
    "dec",
    "doc",
    "docx",
    "epub",
    "exe",
    "hqx",
    "mpg",
    "ogg",
    "rar",
    "rtf",
    "sit",
    "swf",
    "txt",
    "wav",
    "wma",
    "xls",
    "xlsx",
}
_CANDIDATE = re.compile(
    r"\.(?:" + "|".join(sorted(_MEDIA | _OTHER)) + r")\b", re.IGNORECASE | re.ASCII
)
# render_body quotes attributes and escapes angle brackets in their values.
_HREF = re.compile(r'<a\b[^>]*? href="([^"]+)"')


class MediaCheck:
    """Collect download links while the path checker reads the articles."""

    def __init__(self, data: Path) -> None:
        """Read the same media map and podcast aliases as the builder."""
        self.registry = data / "missing-media.jsonl"
        self.links = MediaLinks.read(data)
        self.used: set[str] = set()
        self.unknown: dict[str, Path] = {}
        self.other: dict[str, tuple[str, Path]] = {}

    def _link(self, source: Path, url: str) -> None:
        if (match := self.links.download_key(url)) is None:
            return
        address, key = match
        if address in self.links.missing:
            self.used.add(address)
        elif key not in self.links.recovered:
            name = unquote(key[1]).rstrip().rpartition("/")[2]
            ext = name.rpartition(".")[2].lower()
            # The media server also hosted article pages and author indexes.
            if ext in _MEDIA or (key[0] == _MEDIA_HOST and name and ext not in _PAGES):
                self.unknown.setdefault(address, source)
            elif ext in _OTHER:
                self.other.setdefault(address, (url, source))

    def scan(self, source: Path, markdown: str) -> None:
        """Use the site's Markdown renderer so only actual links count."""
        # Skip rendering most pages. Some links encode the dot before the suffix.
        if (
            not _CANDIDATE.search(markdown)
            and "%2E" not in markdown
            and "%2e" not in markdown
            and _MEDIA_HOST not in markdown.lower()
        ):
            return
        for match in _HREF.finditer(render_body(markdown)):
            self._link(source, unescape(match[1]))

    def scan_sites(self, root: Path) -> None:
        """Include set menus and minisites, excluding source URLs in the headers."""
        for source in sorted((root / "sets").rglob("*.md")):
            metadata, body = read_page(source)
            for area in (metadata.get("layout") or {}).get("areas", []):
                self._link(source, area["href"])
            self.scan(source, body)
        for source in sorted((root / "sites").rglob("*.md")):
            text = source.read_text(encoding="utf-8")
            # The Duelist has YAML headers. Other sites start with a title.
            separator = "\n---\n" if text.startswith("---\n") else "\n"
            self.scan(source, text.partition(separator)[2])

    def finish(self, report: Path) -> int:
        """Write the review list and return the number of errors."""
        errors = 0
        for url in sorted(self.links.missing):
            if not self.links.destination(url)[1]:
                print(f"{self.registry}: already recovered: {url}", file=sys.stderr)
            elif url not in self.used:
                print(f"{self.registry}: no Markdown link uses {url}", file=sys.stderr)
            else:
                continue
            errors += 1
        for url, source in sorted(self.unknown.items()):
            print(f"{source}: unreviewed media link: {url}", file=sys.stderr)
            errors += 1
        with report.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("original_url", "example_link", "example_source"))
            for address, (link, source) in sorted(self.other.items()):
                writer.writerow((address, link, source))
        print(
            f"Checked {len(self.links.missing)} missing media addresses. "
            f"Listed {len(self.other)} other downloads in {report} for review."
        )
        return errors
