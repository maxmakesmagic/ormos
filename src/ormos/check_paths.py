"""Compare archive Markdown paths with the metadata used to build each page."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .check_media import MediaCheck
from .content import ArticleSource
from .html import STORY_DIRECTORIES


def expected_path(article: ArticleSource) -> Path:
    """Derive the file location from the header, retaining the URL's filename."""
    document = article.document
    lang = Path(document.lang)
    parts = document.path.strip("/").split("/")
    filename = parts[-1] + ".md"
    if document.kind == "story":
        parent = document.path.rpartition("/")[0]
        if document.column_slug or (
            document.path not in STORY_DIRECTORIES and parent not in STORY_DIRECTORIES
        ):
            raise ValueError(
                "Expected a story directory or page without an article column"
            )
        return Path(*parts[:-1], filename)
    if document.kind == "deck":
        return lang / "decks" / filename
    if document.kind == "event" and article.event_code:
        # An event can take place in a different year from its coverage.
        if len(parts) != 5 or not parts[2].isdigit() or len(parts[2]) != 4:
            raise ValueError("Expected a four-digit event year in the URL")
        code = article.event_code.replace("_", "-")
        return lang / "events" / parts[2] / code / filename
    # Event coverage published as an article also belongs to a column.
    if document.kind not in {"article", "event"}:
        raise ValueError(f"Unknown document kind {document.kind!r}")
    if not document.column_slug:
        raise ValueError("Missing column_slug for an article")
    year = str(document.year or "undated")
    return lang / "articles" / document.column_slug / year / filename


def check_paths(content: Path, *, media_report: Path | None = None) -> int:
    """Report every misplaced document and return a nonzero status on failure."""
    files = sorted(content.rglob("*.md"))
    if not files:
        print(f"No Markdown files found in {content}", file=sys.stderr)
        return 1
    media = MediaCheck(content.parent / "data") if media_report else None
    errors = 0
    for source in files:
        try:
            article = ArticleSource.read(source)
            if media is not None:
                media.scan(source, article.markdown)
            expected = content / expected_path(article)
            declared = content / (article.document.path.lstrip("/") + ".md")
            if source != declared:
                raise ValueError(f"the header path points to {declared}")
            if source != expected:
                raise ValueError(
                    f"the document metadata places this file at {expected}"
                )
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"{source}: {error}", file=sys.stderr)
            errors += 1
    if media is not None and media_report is not None:
        media.scan_sites(content.parent)
        errors += media.finish(media_report)
    print(
        f"Checked {len(files):,} Markdown files in {content}. Found {errors:,} errors."
    )
    return int(errors != 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--media-report",
        type=Path,
        help="Check missing media and list other unreviewed downloads in this CSV",
    )
    args = parser.parse_args()
    sys.exit(check_paths(Path("content"), media_report=args.media_report))
