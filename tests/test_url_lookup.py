"""Check the source URL to permanent link index."""

import csv
import gzip
import json
from hashlib import sha1
from pathlib import Path

from ormos.build import ArchiveBuilder
from ormos.content import Document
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
