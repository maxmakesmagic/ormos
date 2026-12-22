"""Check that the archive build discovers standalone pages."""

from pathlib import Path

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
    another = site_file(output, "/another").read_text(encoding="utf-8")
    assert '<h1 data-pagefind-meta="title">Another page</h1>' in another
    sitemap = (output / "sitemap-001.xml").read_text(encoding="utf-8")
    assert "<loc>https://archive.ormos.uk/minisites</loc>" in sitemap
    assert "<loc>https://archive.ormos.uk/first</loc>" in sitemap
    assert "<loc>https://archive.ormos.uk/another</loc>" in sitemap
