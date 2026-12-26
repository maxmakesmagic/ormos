"""Check that the archive build discovers standalone pages."""

import json
from hashlib import sha1
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.paths import site_file, write_new


def test_build_standalone_sites(tmp_path: Path) -> None:
    """Publish each Markdown page under its filename."""
    source = tmp_path / "source"
    data = tmp_path / "data"
    data.mkdir()
    write_new(
        source / "content" / "sample.md",
        "---\nid: sample\npath: /en/articles/sample\nkind: article\ntitle: Sample\n---\n",
    )
    for slug, title in (("first", "First & Second"), ("another", "Another page")):
        write_new(source / "sites" / f"{slug}.md", f"# {title}\n\n**Page body**\n")
    write_new(source / "sites/first/map.md", "# Map\n\n[Menu](/first)\n")
    module = 'import "./controls.js";\n'
    write_new(source / "sites/first/map.js", module)
    write_new(source / "sites/first/controls.js", "export const zoom = 2;\n")
    write_new(source / "sites/first/story.md", "# Story\n")
    video = f"https://media.ormos.uk/ab/cd/abcd{'0' * 60}.mp4"
    write_new(
        source / "sites/first/movie.md",
        "# Trailer\n\n"
        f'<video src="{video}" controls playsinline preload="metadata" aria-label="Trailer" '
        'poster="https://i.ormos.uk/poster.png" autoplay onplay="discard()"></video>\n',
    )
    css = "figure { margin: 0 }\n"
    write_new(source / "sites/first.css", css)

    output = tmp_path / "site"
    ArchiveBuilder(source, data, output, 1).build()

    home = site_file(output, "/").read_text(encoding="utf-8")
    assert 'class="site-header"' not in home
    assert '<a href="/minisites">Minisites</a> <span class="count">2</span>' in home

    minisites = site_file(output, "/minisites").read_text(encoding="utf-8")
    assert "<h1>Minisites</h1>" in minisites
    assert '<a href="/minisites" aria-current="page">Minisites</a>' in minisites
    assert '<a href="/first">First &amp; Second</a>' in minisites
    assert '<a href="/another">Another page</a>' in minisites

    first = site_file(output, "/first").read_text(encoding="utf-8")
    assert '<h1 data-pagefind-meta="title">First &amp; Second</h1>' in first
    assert '<link rel="canonical" href="/first">' in first
    assert 'class="site-header"' in first
    assert '<li><a href="/minisites">Minisites</a></li>' in first
    assert "<strong>Page body</strong>" in first
    assert '<link rel="stylesheet" href="/assets/sites/first.css">' in first
    assert (output / "assets/sites/first.css").read_text(encoding="utf-8") == css
    assert "/first/map" not in minisites
    feature = site_file(output, "/first/map").read_text(encoding="utf-8")
    assert '<link rel="canonical" href="/first/map">' in feature
    assert '<link rel="stylesheet" href="/assets/sites/first.css">' in feature
    assert '<a href="/first">Menu</a>' in feature
    assert '<script type="module" src="/assets/sites/first/map.js"></script>' in feature
    scripts = output / "assets/sites/first"
    assert (scripts / "map.js").read_text(encoding="utf-8") == module
    assert (scripts / "controls.js").is_file()
    assert "controls.js" not in feature
    assert "map.js" not in first
    story = site_file(output, "/first/story").read_text(encoding="utf-8")
    assert "map.js" not in story
    assert "media-src" not in story
    movie = site_file(output, "/first/movie").read_text(encoding="utf-8")
    assert "media-src 'self' https://media.ormos.uk" in movie
    assert f'<video src="{video}"' in movie
    assert "controls" in movie and "playsinline" in movie
    assert 'preload="metadata"' in movie and 'aria-label="Trailer"' in movie
    assert 'poster="https://i.ormos.uk/poster.png"' in movie
    assert "autoplay" not in movie and "onplay" not in movie
    another = site_file(output, "/another").read_text(encoding="utf-8")
    assert "/assets/sites/" not in another
    assert '<h1 data-pagefind-meta="title">Another page</h1>' in another
    sitemap = (output / "sitemap-001.xml").read_text(encoding="utf-8")
    assert "<loc>https://archive.ormos.uk/minisites</loc>" in sitemap
    assert "<loc>https://archive.ormos.uk/first</loc>" in sitemap
    assert "<loc>https://archive.ormos.uk/first/map</loc>" in sitemap
    assert "<loc>https://archive.ormos.uk/another</loc>" in sitemap


def test_nested_minisite(tmp_path: Path) -> None:
    """Keep a nested menu distinct from the feature pages of either site."""
    source = tmp_path / "source"
    output = tmp_path / "site"
    data = tmp_path / "data"
    data.mkdir()
    write_new(
        source / "content/sample.md",
        "---\nid: sample\npath: /en/articles/sample\nkind: article\ntitle: Sample\n---\n",
    )
    sites = source / "sites"
    write_new(sites / "journal.md", "# Journal\n")
    write_new(sites / "journal/library.md", "# Library\n")
    write_new(sites / "journal/library.css", "#notes { color: brown }\n")
    library = sites / "journal/library"
    write_new(library / "index.js", "export const menu = true;\n")
    write_new(library / "history.md", '# History\n\n<p id="note">A note</p>\n')
    write_new(library / "history.js", "export const notes = true;\n")
    write_new(library / "books/index.md", "# Books\n")
    write_new(library / "books/history.md", "# History books\n")
    books = "/journal/library/books/history"
    url = "http://www.wizards.com/history/note.html"
    capture = f"https://web.archive.org/web/19990101000000/{url}"
    note = "/journal/library/history#note"
    sources = library / "sources.jsonl"
    book_url = "http://www.wizards.com/books/history.html"
    book_capture = f"https://web.archive.org/web/20020203000000/{book_url}"
    write_new(
        sources,
        json.dumps({"url": url, "wayback_url": capture, "path": note})
        + "\n"
        + json.dumps({"url": book_url, "wayback_url": book_capture, "path": books}),
    )

    ArchiveBuilder(source, data, output, 1).build()
    listing = site_file(output, "/minisites").read_text()
    assert '<a href="/journal/library">Library</a>' in listing
    assert "/journal/library/history" not in listing
    section = "/journal/library/books"
    assert section not in listing
    index = site_file(output, section).read_text()
    assert "Books" in index
    assert "/assets/sites/journal/library.css" in index
    assert "index.js" not in index
    assert not site_file(output, f"{section}/index").exists()
    assert books not in listing
    book_page = site_file(output, books).read_text()
    assert "History books" in book_page
    assert "/assets/sites/journal/library.css" in book_page
    assert "history.js" not in book_page
    home = site_file(output, "/journal/library").read_text()
    history = site_file(output, "/journal/library/history").read_text()
    assert "/assets/sites/journal/library/index.js" in home
    assert "index.js" not in history
    assert "/assets/sites/journal/library/history.js" in history
    assert "history.js" not in home
    assert "/assets/sites/journal/library.css" in home
    assert "/assets/sites/journal/library.css" in history
    assert (output / "assets/sites/journal/library.css").is_file()
    assert "/journal/library/history</loc>" in (output / "sitemap-001.xml").read_text()
    for address, target in (
        (url, note),
        (capture, note),
        (book_url, books),
        (book_capture, books),
    ):
        key = sha1(address.encode(), usedforsecurity=False).hexdigest()
        bucket = output / "assets/url-lookup" / f"{key[:2]}.json"
        assert json.loads(bucket.read_text())[key[2:]] == target

    sources.write_text(sources.read_text().replace(note, "/journal/unknown"))
    with pytest.raises(ValueError, match="Unknown minisite page"):
        ArchiveBuilder(source, data, tmp_path / "invalid", 1).build()
