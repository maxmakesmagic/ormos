"""Connect verified translations without replacing individual archive pages."""

from collections.abc import Collection
from dataclasses import replace
from pathlib import Path

from .content import Document
from .html import render_template
from .paths import FileDigest, read_json_lines, site_file, write_html


def _resolve_originals(documents: dict[str, Document], redirects: Path) -> None:
    """Follow retired permanent IDs left behind by earlier article merges."""
    missing = {
        doc.translation_of
        for doc in documents.values()
        if doc.translation_of and doc.translation_of not in documents
    }
    if not missing or not redirects.is_file():
        return

    aliases = {
        row["path"].removeprefix("/id/"): row["target"]
        for row in read_json_lines(redirects)
        if row.get("kind") == "retired-id"
    }
    paths = {aliases[key] for key in missing if key in aliases}
    originals = {doc.path: doc.id for doc in documents.values() if doc.path in paths}
    for doc in documents.values():
        if doc.translation_of in missing:
            parent = originals.get(aliases.get(doc.translation_of, ""))
            if parent:
                documents[doc.id] = replace(doc, translation_of=parent)


def edition_groups(records: Collection[Document]) -> dict[str, list[Document]]:
    """Collect only the editions present in this particular selection."""
    groups: dict[str, list[Document]] = {
        doc.translation_of: [] for doc in records if doc.translation_of
    }
    if not groups:
        return {}
    for doc in records:
        if doc.original_id in groups:
            groups[doc.original_id].append(doc)
    # Some event captures are marked as translations of another copy in the
    # same language. Don't hide either capture or offer duplicate language links.
    multiple = {
        key: group
        for key, group in groups.items()
        if len(group) > 1 and len({doc.lang for doc in group}) == len(group)
    }
    for group in multiple.values():
        group.sort(key=lambda doc: (bool(doc.translation_of), doc.lang, doc.path))
    return multiple


def browse_rows(
    records: list[Document],
) -> tuple[list[Document], dict[str, list[Document]]]:
    """Keep the original when eligible, otherwise the first available translation."""
    groups = edition_groups(records)
    if not groups:
        return records, {}
    rows = [
        doc
        for doc in records
        if doc.original_id not in groups or groups[doc.original_id][0] is doc
    ]
    return rows, groups


def link_editions(
    output: Path,
    documents: dict[str, Document],
    redirects: Path,
    html_digests: dict[str, FileDigest],
) -> None:
    """Add language links after restoring the independently cached pages."""
    _resolve_originals(documents, redirects)
    for editions in edition_groups(documents.values()).values():
        for document in editions:
            path = site_file(output, document.path)
            html = path.read_text(encoding="utf-8")
            marker = '</header>\n<div class="article-body"'
            if marker not in html:
                raise ValueError(f"Missing article header in {document.path}")
            links = render_template(
                "editions.html", editions=editions, current=document
            )
            html_digests[document.path] = write_html(
                path, html.replace(marker, links + marker, 1), overwrite=True
            )
