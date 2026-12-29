"""Exercise partial restores, including changes outside the Markdown source."""

import logging
import subprocess
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest

from ormos import html_cache
from ormos.build import ArchiveBuilder
from ormos.card_links import CardLink, CardLinks
from ormos.content import Document
from ormos.html_cache import HtmlCache
from ormos.media_links import MediaLinks
from ormos.paths import site_file, write_html, write_new
from ormos.upload_plan import SiteObject, UploadPlan


def _files(directory: Path) -> dict[Path, bytes]:
    return {
        p.relative_to(directory): p.read_bytes()
        for p in directory.rglob("*")
        if p.is_file()
    }


def test_partial_build(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Refresh history links, indexes and navigation around cached articles."""
    source = tmp_path / "source"
    data = source / "data"
    data.mkdir(parents=True)
    cache = tmp_path / "html"
    caplog.set_level(logging.INFO, logger="ormos.build")

    def article(name: str, day: int) -> Path:
        path = f"/en/articles/vanguard/2005/{name}"
        file = source / f"content{path}.md"
        write_new(
            file,
            f"---\nid: {name}\nkind: article\npath: {path}\ntitle: {name}\n"
            "authors: [{slug: writer, name: Writer}]\ncolumn_slug: vanguard\n"
            "column: Vanguard\npublished: '2005-04-28'\n"
            f"history:\n  series: vanguard\n  first_seen: '2005-05-{day:02d}'\n---\n"
            f'<div id="transcript"><table><tr><td>{name}</td></tr></table></div>',
        )
        return file

    first = article("first", 1)
    article("second", 2)
    third = article("third", 3)
    build = ArchiveBuilder(source, data, tmp_path / "initial", 1, html_cache=cache)
    build.build()
    assert "Restored 0 of 3 HTML documents" in caplog.text
    third.unlink()
    first.write_text(first.read_text().replace("title: first", "title: Revised"))
    article("another", 4)

    updated = replace(
        build,
        output=tmp_path / "updated",
        inventory=tmp_path / "updated.ndjson",
        pagefind_cache=tmp_path / "shards",
    )
    repeat = replace(
        updated, output=tmp_path / "repeat", inventory=tmp_path / "repeat.ndjson"
    )
    read = SiteObject.from_file

    def fallback(root: Path, key: str, redirect: str | None) -> SiteObject:
        assert not key.endswith((".html", ".pf_fragment"))
        assert not key.startswith(("pagefind/part-", "assets/mana/"))
        assert key != "assets/archive.css"
        return read(root, key, redirect)

    with monkeypatch.context() as patch:
        patch.setattr(SiteObject, "from_file", staticmethod(fallback))
        caplog.set_level(logging.INFO, logger="ormos.search")
        updated.build()
        assert "Restored 1 of 3 HTML documents" in caplog.text
        repeat.build()
    assert "Reused Pagefind shard" in caplog.text
    assert "Restored 3 of 3 HTML documents" in caplog.text
    clean = replace(build, output=tmp_path / "clean", html_cache=None)
    clean.build()
    assert _files(clean.output) == _files(updated.output) == _files(repeat.output)
    plan = tmp_path / "plan"
    UploadPlan(clean.output, updated.inventory, (), plan).write()
    assert (plan / "inventory.ndjson").read_bytes() == updated.inventory.read_bytes()
    assert updated.inventory.read_bytes() == repeat.inventory.read_bytes()
    assert not (plan / "upload.ndjson").stat().st_size
    assert not (plan / "removed.ndjson").stat().st_size


def test_git_edits_and_damaged_records(tmp_path: Path) -> None:
    """Detect unstaged edits and corrupt records without publishing stale output."""
    source = tmp_path / "repo/content/article.md"
    write_new(source, "original")
    repo = source.parent.parent
    subprocess.run(["git", "init", "--quiet"], cwd=repo, check=True)
    subprocess.run(["git", "add", "content"], cwd=repo, check=True)
    article = Document.read({"id": "a", "kind": "article", "path": "/a"})
    output = tmp_path / "output"
    digest = write_html(site_file(output, article.path), "résumé\r\n")

    def cache() -> HtmlCache:
        return HtmlCache(
            tmp_path / "html",
            source.parent,
            None,
            MediaLinks(frozenset(), {}),
            CardLinks({}, {}, {}),
            {},
        )

    original = cache()
    assert b"article.md" in original.blobs
    original.save(source, output, article)
    assert cache().restore(source, tmp_path / "fresh") == (article, digest)
    assert _files(output) == _files(tmp_path / "fresh")
    with pytest.raises(FileExistsError):
        cache().restore(source, output)
    source.write_text("changed")
    assert cache().restore(source, tmp_path / "edited") is None
    original = cache()
    original.save(source, output, article)
    assert cache().restore(source, tmp_path / "changed") == (article, digest)
    next((tmp_path / "html").rglob("*.page")).write_bytes(b"interrupted")
    assert cache().restore(source, tmp_path / "damaged") is None
    assert not (tmp_path / "damaged").exists()


def test_render_inputs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Apply shared settings to all pages and article-specific mappings to their owners."""
    source = tmp_path / "article.md"
    write_new(source, "article")
    article = Document.read({"id": "a", "kind": "article", "path": "/a"})
    output = tmp_path / "output"
    digest = write_html(site_file(output, article.path), "body")
    cards = CardLinks({}, {}, {})
    links = MediaLinks(frozenset(), {})

    def cache(media: MediaLinks = links, catalogue: CardLinks = cards) -> HtmlCache:
        return HtmlCache(tmp_path / "html", tmp_path, None, media, catalogue, {})

    cache().save(source, output, article)
    other = replace(links, inline_images={"/other": {"old": "new"}})
    assert cache(other).restore(source, tmp_path / "other") == (article, digest)
    for media in (
        replace(links, require_direct_downloads=True),
        replace(links, page_urls={"url": "/new"}),
        replace(links, missing=frozenset({"url"})),
        replace(links, inline_images={"/a": {"old": "new"}}),
        replace(links, video_pages={"a": {"movie": "/videos/movie"}}),
    ):
        assert cache(media).restore(source, tmp_path / "miss") is None
    changed = CardLinks({"card": CardLink("Card", "url")}, {}, {})
    assert cache(catalogue=changed).restore(source, tmp_path / "miss") is None
    monkeypatch.setattr(
        html_cache, "_renderer", lambda: sha256(b"template edit").digest()
    )
    assert cache().restore(source, tmp_path / "miss") is None


def test_published_cache_rejected(tmp_path: Path) -> None:
    """Keep the cache separate from the site even on a first build."""
    source = tmp_path / "source"
    (source / "content").mkdir(parents=True)
    output = tmp_path / "site"
    build = ArchiveBuilder(source, source, output, 1, html_cache=output / "cache")
    with pytest.raises(ValueError, match="HTML cache must be outside"):
        build.build()
