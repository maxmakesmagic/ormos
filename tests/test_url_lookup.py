"""Check the source URL to permanent link index."""

import csv
import gzip
import json
from hashlib import sha1
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.column_links import column_urls
from ormos.content import Document
from ormos.paths import site_file, write_new
from ormos.site import Site
from ormos.url_lookup import write_url_lookup


def _lookup(output: Path, url: str) -> str:
    key = sha1(url.encode("utf-8"), usedforsecurity=False).hexdigest()
    path = output / "assets" / "url-lookup" / f"{key[:2]}.json"
    bucket: dict[str, str] = json.loads(path.read_text(encoding="utf-8"))
    return bucket[key[2:]]


def test_url_lookup_keeps_queries_and_resolves_current_permalinks(
    tmp_path: Path,
) -> None:
    """Resolve old routes and retain the exported language binding."""
    site = Site(tmp_path)
    en = "http://www.wizards.com/default.asp?x=mtgcom/feature/1"
    fr = f"{en}&lang=fr"
    site.add_document(
        Document.read(
            {
                "id": "en1",
                "kind": "article",
                "path": "/en/one",
                "sources": [{"url": fr}],
            }
        )
    )
    site.add_document(
        Document.read(
            {
                "id": "fr1",
                "kind": "article",
                "path": "/fr/one",
                "lang": "fr",
                "sources": [{"url": en}],
            }
        )
    )
    site.redirect("/en/old-title", "/en/one", "old-path")

    source = tmp_path / "wizards-urls.csv"
    with source.open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream).writerows(
            [
                ("old_url", "new_url"),
                (en, "https://archive.ormos.uk/en/old-title"),
                (fr, "https://archive.ormos.uk/fr/one"),
            ]
        )

    write_url_lookup(site, source)

    assert _lookup(tmp_path, en) == "/id/en1"
    assert _lookup(tmp_path, fr) == "/id/fr1"


def test_url_lookup_picks_one_permalink_for_each_capture(tmp_path: Path) -> None:
    """Index new source URLs and choose a stable target for shared URLs."""
    site = Site(tmp_path)
    unique = "https://magic.wizards.com/legacy/unique"
    shared = "https://magic.wizards.com/legacy/shared"
    for number in (1, 2):
        site.add_document(
            Document.read(
                {
                    "id": f"event{number}",
                    "kind": "event",
                    "path": f"/en/events/event{number}",
                    "title": f"Event {number}",
                    "source": {"url": unique if number == 1 else shared},
                    "sources": [{"url": shared}],
                }
            )
        )

    write_url_lookup(site, None)

    assert _lookup(tmp_path, unique) == "/id/event1"
    assert _lookup(tmp_path, shared) == "/id/event1"


def test_build_expands_and_indexes_the_compressed_url_map(tmp_path: Path) -> None:
    """Publish the plain CSV and look up exact URLs from the compressed input."""
    data = tmp_path / "data"
    data.mkdir()
    output = tmp_path / "site"
    output.mkdir()
    site = Site(output)
    url = r"http://magic.wizards.com/legacy/article?x=one\u0026y=two"
    csv_bytes = f"old_url,new_url\r\n{url},https://archive.ormos.uk/en/one\r\n".encode()
    (data / "wizards-urls.csv.gz").write_bytes(gzip.compress(csv_bytes, mtime=0))
    site.add_document(
        Document.read({"id": "en1", "kind": "article", "path": "/en/one"})
    )

    ArchiveBuilder._add_url_lookup(site, data)

    assert (output / "wizards-urls.csv").read_bytes() == csv_bytes
    assert _lookup(output, url) == "/id/en1"
    shards = output / "assets" / "url-lookup"
    assert {path.name for path in shards.iterdir()} == {
        f"{prefix:02x}.json" for prefix in range(256)
    }
    assert (
        sum(
            len(json.loads(path.read_text(encoding="utf-8")))
            for path in shards.iterdir()
        )
        == 1
    )


def test_academy_links(tmp_path: Path) -> None:
    """Render classic articles, the welcome page and the column at different URLs."""
    source = tmp_path / "source"
    output = tmp_path / "web"
    data = source / "data"
    data.mkdir(parents=True)
    write_new(
        data / "column-links.jsonl",
        '{"column_slug":"academy","archive_name":"MagicAcademy"}\n',
    )
    directory = "/en/articles/academy"
    lesson = f"{directory}/2006/12-02-your-first-sealed-deck"
    welcome = f"{directory}/2006/07-14-magic-academy"
    primer = "/en/articles/feature/2007/01-15-planar-chaos-prerelease-primer"
    replay = "https://web.archive.org/web/20070114000000/"
    old = "http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/"
    index = old + "columnarchive&column=MagicAcademy"
    node = "https://magic.wizards.com/en/node/704951"
    reused = "https://magic.wizards.com/en/node/594781"
    classic = "http://www.wizards.com/default.asp?x=mtgcom/academy/"
    for key, path in [("14", lesson), ("home", welcome)]:
        write_new(
            source / f"content{path}.md",
            f"---\nid: page{key}\nkind: article\npath: {path}\n"
            f"column_slug: academy\ncolumn: Magic Academy\nsource:\n  url: {classic}{key}\n"
            + (
                f"source_aliases:\n- {node}\n- {replay}{reused}\n"
                if key == "14"
                else ""
            )
            + "---\nArticle\n",
        )
    write_new(
        source / f"content{primer}.md",
        f"---\nid: primer\nkind: article\npath: {primer}\n---\n"
        f"[Part One]({replay}{old}academy/14) [Magic Academy]({replay}{index}) "
        f"[Welcome]({old}academy/home) [Drupal]({replay}{node}) "
        f"[Dated]({replay}{reused}) [Other use]({reused}) "
        f"[German]({classic}14,,de) [Unknown]({classic}99) "
        f"[Deck](http://archive.wizards.com/cards.dek?x=mtgcom/academy/14)\n",
    )

    ArchiveBuilder(source, data, output, 1).build()
    page = site_file(output, primer).read_text()
    for label in ("Part One", "Drupal", "Dated"):
        assert f'href="{lesson}">{label}</a>' in page
    assert f'href="{directory}">Magic Academy</a>' in page
    assert f'href="{welcome}">Welcome</a>' in page
    assert f'href="{reused}">Other use</a>' in page
    assert f'href="{classic}14,,de">German</a>' in page
    assert f'href="{classic}99">Unknown</a>' in page
    assert 'href="http://archive.wizards.com/cards.dek?x=mtgcom/academy/14"' in page
    assert _lookup(output, old + "academy/14") == "/id/page14"
    assert _lookup(output, index) == directory
    assert site_file(output, directory).is_file()


def test_conflicting_column_sources(tmp_path: Path) -> None:
    """Never choose between two lessons by filename order."""
    write_new(
        tmp_path / "column-links.jsonl",
        '{"column_slug":"academy","archive_name":"MagicAcademy"}\n',
    )
    for name in ("first", "second"):
        path = f"/en/articles/academy/2006/{name}"
        write_new(
            tmp_path / f"{path[1:]}.md",
            f"---\nid: {name}\nkind: article\npath: {path}\ncolumn_slug: academy\n"
            "source:\n  url: http://www.wizards.com/default.asp?x=mtgcom/academy/4\n---\n",
        )
    with pytest.raises(ValueError, match="Conflicting column selector"):
        column_urls(tmp_path, tmp_path)


def test_column_map_controls_which_links_resolve(tmp_path: Path) -> None:
    """Support different historical names without guessing from the column title."""
    content = tmp_path / "content"
    old = "http://www.wizards.com/default.asp?x=mtgcom/"
    for slug, prefix in (("first", "first"), ("second", "oldname"), ("third", "third")):
        path = f"/en/articles/{slug}/2006/article"
        write_new(
            content / f"{path[1:]}.md",
            f"---\nid: {slug}\nkind: article\npath: {path}\ncolumn_slug: {slug}\n"
            f"source:\n  url: {old}{prefix}/1\n---\n",
        )
    assert column_urls(content, tmp_path) == {}
    mapping = tmp_path / "column-links.jsonl"
    write_new(
        mapping,
        '{"column_slug":"first","archive_name":"FirstColumn"}\n'
        '{"column_slug":"second","archive_name":"ColumnTwo","selector":"oldname"}\n',
    )
    links = column_urls(content, tmp_path)
    assert links[old + "first/1"] == "/en/articles/first/2006/article"
    assert links[old + "oldname/1"] == "/en/articles/second/2006/article"
    assert links[old + "columnarchive&column=ColumnTwo"] == "/en/articles/second"
    assert old + "second/1" not in links
    assert old + "third/1" not in links

    with mapping.open("a") as stream:
        stream.write('{"column_slug":"third","archive_name":"ColumnTwo"}\n')
    with pytest.raises(ValueError, match="Conflicting column selector"):
        column_urls(content, tmp_path)
