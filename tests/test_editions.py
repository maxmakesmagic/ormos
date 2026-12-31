"""Exercise language links and the scope of combined archive listings."""

import json
from dataclasses import replace
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.content import ArticleSource, Document, Person
from ormos.editions import link_editions
from ormos.paths import FileDigest, site_file, write_html
from ormos.site import Site
from ormos.videos import VideoLibrary

TRIBAL = (
    ("xdfv89sn", "en", "Tribal's in Your Court", "2002-09-23"),
    ("da2ts6s7", "de", "Stämme im Heim", "2002-10-03"),
    ("1ytsmwft", "es", "Tribus en la corte", "2002-10-01"),
)


def _editions() -> list[Document]:
    return [
        Document.read(
            {
                "id": key,
                "kind": "article",
                "lang": lang,
                "path": f"/{lang}/articles/makingmagic/2002/09-23-tribals-in-your-court",
                "title": title,
                "published": date,
                "column_slug": "makingmagic",
                "column": "Making Magic",
                "authors": [{"name": "Mark Rosewater", "slug": "markrosewater"}],
                "translation_of": "xdfv89sn" if lang != "en" else None,
            }
        )
        for key, lang, title, date in TRIBAL
    ]


def _build(root: Path, documents: list[Document]) -> Site:
    site = Site(root / "site")
    for doc in documents:
        site.add_document(doc)
        site.html_digests[doc.path] = write_html(
            site_file(site.output, doc.path), ArticleSource(doc, "Body").render()
        )
    link_editions(
        site.output, site.entries, root / "redirects.jsonl", site.html_digests
    )
    site.navigation(VideoLibrary((), {}))
    ArchiveBuilder._add_redirects(site, root)
    return site


def _html(site: Site, path: str) -> str:
    return site_file(site.output, path).read_text(encoding="utf-8")


def test_link_editions_and_group_before_pagination(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Use the original date for a combined row and local dates for each edition."""
    monkeypatch.setattr("ormos.site.PAGE_SIZE", 1)
    en, de, es = _editions()
    other = replace(en, id="other", path="/en/other", published="2002-09-30")
    site = _build(tmp_path, [de, other, es, en])
    assert site.search_documents() == [de, other, es, en]
    for doc in (en, de, es):
        html = _html(site, doc.path)
        assert site.redirects[f"/id/{doc.id}"].target == doc.path
        assert site.html_digests[doc.path] == FileDigest.of(html.encode())
        assert f'<html lang="{doc.lang}">' in html
        assert f'datetime="{doc.published}"' in html
        nav = html.split('<nav class="article-editions"', 1)[1].split("</nav>", 1)[0]
        assert "data-pagefind-ignore" in nav
        assert nav.count('aria-current="page"') == 1
        for edition, label in ((en, "English"), (de, "Deutsch"), (es, "Español")):
            assert f'href="{edition.path}" hreflang="{edition.lang}"' in nav
            assert f">{label}</a>" in nav
            if edition == doc:
                assert f'aria-current="page">{label}</a>' in nav

    for path in ("/columns/makingmagic", "/authors/markrosewater"):
        table = _html(site, path).split("<tbody>")[1].split("</tbody>")[0]
        assert table.count("<tr>") == 2
        assert table.count('class="edition-links"') == 1
        assert table.index(en.path) < table.index(other.path)
        assert de.path in table and es.path in table
        assert 'data-sort-value="Tribal&#x27;s in Your Court"' in table
    for path in ("/de/articles/makingmagic", "/de/authors/markrosewater"):
        local = _html(site, path)
        assert de.path in local and de.title in local and de.published in local
        assert en.path not in local and es.path not in local

    for path in ("/articles/all", "/years/2002"):
        assert other.path in _html(site, path)
        second = _html(site, f"{path}/page/2")
        assert all(doc.path in second for doc in (en, de, es))
        assert f"{path}/page/3" not in site.paths
    assert "Browse 2 archived articles" in _html(site, "/articles")
    for path in ("/columns", "/authors", "/years"):
        assert '<span class="count">2</span>' in _html(site, path)


def test_only_group_editions_eligible_for_each_list(tmp_path: Path) -> None:
    """Keep the credited edition when the original belongs to a different list."""
    en, de, es = _editions()
    writer = Person("writer", "Writer")
    de = replace(de, authors=(writer,), column_slug="feature", published="2003-01-01")
    site = _build(tmp_path, [en, de, es])
    for path in ("/authors/writer", "/columns/feature", "/years/2003"):
        page = _html(site, path)
        assert de.path in page and en.path not in page and es.path not in page
    for path in ("/authors/markrosewater", "/columns/makingmagic", "/years/2002"):
        page = _html(site, path)
        assert en.path in page and es.path in page and de.path not in page
    assert "Writer" in _html(site, de.path)
    assert en.path in _html(site, de.path)


def test_unavailable_original(tmp_path: Path) -> None:
    """Keep single translations and link siblings without inventing a parent."""
    en, de, es = _editions()
    other = replace(es, id="other", path="/es/other", translation_of="missing")
    site = _build(tmp_path, [de, es, other])
    combined = _html(site, "/articles/all")
    assert "Browse 2 archived articles" in _html(site, "/articles")
    assert en.path not in combined and en.path not in _html(site, de.path)
    assert de.path in combined and es.path in _html(site, de.path)
    assert other.path in combined
    assert "article-editions" not in _html(site, other.path)


def test_same_language_event_captures(tmp_path: Path) -> None:
    """Two captures in the same language are not different language editions."""
    first = Document.read(
        {
            "id": "report",
            "kind": "event",
            "lang": "ja",
            "path": "/ja/events/2002/osaka/report",
        }
    )
    second = replace(first, id="copy", path=first.path + "-2", translation_of=first.id)
    site = _build(tmp_path, [first, second])
    for path in ("/events/all", "/ja/events/2002/osaka"):
        page = _html(site, path)
        assert f'href="{first.path}"' in page and f'href="{second.path}"' in page
        assert "edition-links" not in page
    assert "article-editions" not in _html(site, first.path)


def test_retired_original_id(tmp_path: Path) -> None:
    """A retired article ID still leads to the surviving edition."""
    en, de, _ = _editions()
    (tmp_path / "redirects.jsonl").write_text(
        json.dumps({"path": "/id/old", "target": en.path, "kind": "retired-id"}),
        encoding="utf-8",
    )
    site = _build(tmp_path, [en, replace(de, translation_of="old")])
    assert de.path in _html(site, en.path)
    assert en.path in _html(site, de.path)
    assert "Browse 1 archived article." in _html(site, "/articles")


def test_editions_change_around_a_cached_original(tmp_path: Path) -> None:
    """Restore the same original with and without its translation."""
    source = tmp_path / "input"
    content = source / "content"
    (content / "en").mkdir(parents=True)
    (content / "es").mkdir()
    data = source / "data"
    data.mkdir()
    (content / "en/original.md").write_text(
        "---\nid: original\nkind: article\n---\nOriginal",
        encoding="utf-8",
    )
    build = ArchiveBuilder(
        source, data, tmp_path / "first", 1, html_cache=tmp_path / "cache"
    )
    build.build()
    before = site_file(build.output, "/en/original").read_bytes()
    translation = content / "es/spanish.md"
    translation.write_text(
        "---\nid: spanish\nkind: article\nlang: es\n"
        "translation_of: original\n---\nTraducción",
        encoding="utf-8",
    )
    updated = replace(build, output=tmp_path / "updated")
    updated.build()
    assert (
        b'href="/es/spanish"' in site_file(updated.output, "/en/original").read_bytes()
    )
    translation.unlink()
    final = replace(build, output=tmp_path / "final")
    final.build()
    assert site_file(final.output, "/en/original").read_bytes() == before
