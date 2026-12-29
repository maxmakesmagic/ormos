"""Check the Pagefind bundle produced for the archive."""

import json
import logging
import os
from gzip import decompress
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import pytest

from ormos.content import ArticleSource, Document
from ormos.paths import site_file, write_html, write_new
from ormos.search import PAGEFIND_VERSION, SearchIndex
from ormos.search_order import write_search_order

ARTICLES = (
    ("en", "mox", "Mox Sapphire", "The sapphire artifact adds blue mana."),
    ("en", "lotus", "Black Lotus", "Play the lotus before the sapphire."),
    ("ja", "tournament", "大会の結果", "トーナメントの結果を発表しました。"),
    ("ja", "report", "試合のレポート", "決勝戦のデッキを紹介します。"),
)


@pytest.fixture
def search_plan(tmp_path: Path) -> Path:
    """Keep the release's shard membership and member order fixed."""
    plan = tmp_path / "search-plan.json"
    plan.write_text(
        json.dumps(
            {
                "version": 1,
                "pagefind_version": PAGEFIND_VERSION,
                "shards": [
                    {
                        "name": f"part-{number:03}",
                        "paths": [
                            f"/{lang}/articles/{slug}" for lang, slug, *_ in rows
                        ],
                    }
                    for number, rows in enumerate((ARTICLES[:2], ARTICLES[2:]), 1)
                ],
            }
        ),
        encoding="utf-8",
    )
    return plan


def _build(
    site: Path,
    plan: Path | None,
    *,
    reverse: bool = False,
    changed_body: str | None = None,
    cache: Path | None = None,
    excluded: tuple[str, ...] = (),
) -> Path:
    documents = []
    digests = {}
    for lang, slug, title, body in reversed(ARTICLES) if reverse else ARTICLES:
        metadata = {
            "id": slug,
            "kind": "article",
            "lang": lang,
            "path": f"/{lang}/articles/{slug}",
            "title": title,
        }
        if slug in excluded:
            metadata["search_exclusion"] = "Missing card pool."
        document = Document.read(metadata)
        if slug == "mox" and changed_body is not None:
            body = changed_body
        article = ArticleSource(document, body)
        digests[document.path] = write_html(
            site_file(site, document.path), article.render()
        )
        documents.append(document)
    SearchIndex(site, cache, html_digests=digests).build(documents, plan)
    return site / "pagefind"


def _bundle_files(bundle: Path) -> dict[Path, str]:
    return {
        path.relative_to(bundle): sha256(path.read_bytes()).hexdigest()
        for path in bundle.rglob("*")
        if path.is_file()
    }


@pytest.mark.parametrize("reason", [None, True, False, "  "])
def test_search_exclusion_requires_a_reason(reason: object) -> None:
    """Reject empty reasons and YAML flags."""
    with pytest.raises(ValueError, match="search exclusion reason for mox"):
        Document.read(
            {
                "id": "mox",
                "kind": "article",
                "path": "/en/articles/mox",
                "search_exclusion": reason,
            }
        )


@pytest.mark.parametrize("use_plan", [True, False], ids=["planned", "unplanned"])
def test_search_exclusion(tmp_path: Path, search_plan: Path, use_plan: bool) -> None:
    """Omit excluded documents and empty shards from both indexes."""
    bundle = _build(
        tmp_path / "site",
        search_plan if use_plan else None,
        excluded=("mox", "lotus", "report"),
    )
    assert (bundle / "pagefind.js").is_file()
    if use_plan:
        assert not (bundle / "part-001").exists()
        assert (bundle / "part-002").is_dir()
    for directory in (bundle, bundle / "titles"):
        manifest = json.loads((directory / "shards.json").read_bytes())
        assert set(manifest) == {"ja"}
        (shard,) = manifest["ja"]
        (fragment,) = (bundle.parent / shard.lstrip("/") / "fragment").glob(
            "*.pf_fragment"
        )
        record = json.loads(
            decompress(fragment.read_bytes()).removeprefix(b"pagefind_dcd")
        )
        assert (
            record["url"].removesuffix("/index.html").rstrip("/")
            == "/ja/articles/tournament"
        )


@pytest.mark.parametrize("use_plan", [True, False], ids=["planned", "unplanned"])
def test_search_bundle_is_reproducible(
    tmp_path: Path,
    search_plan: Path,
    use_plan: bool,
) -> None:
    """Write identical search files when article enumeration changes."""
    plan = search_plan if use_plan else None
    before = _build(tmp_path / "before", plan)
    after = _build(tmp_path / "after", plan, reverse=True)

    manifest = json.loads((before / "shards.json").read_text(encoding="utf-8"))
    assert set(manifest) == {"en", "ja"}
    assert list(before.rglob("*.pf_index"))
    assert _bundle_files(before) == _bundle_files(after)


@pytest.mark.skipif(
    not os.environ.get("ORMOS_PAGEFIND_BINARY"), reason="requires pagefind-ormos"
)
def test_static_full_text_matches_node(
    tmp_path: Path,
    search_plan: Path,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Switch drivers without reusing an index from the other executable."""
    cache = tmp_path / "cache"
    static = _build(tmp_path / "static", search_plan, cache=cache)
    monkeypatch.delenv("ORMOS_PAGEFIND_BINARY")
    with caplog.at_level(logging.INFO, logger="ormos.search"):
        node = _build(tmp_path / "node", search_plan, cache=cache)
    assert not any("Reused Pagefind shard" in msg for msg in caplog.messages)
    assert _bundle_files(static).keys() == _bundle_files(node).keys()
    for path in _bundle_files(static):
        actual, expected = (root / path for root in (static, node))
        if path.name.startswith("wasm."):
            # The two builds of the same runtime have different gzip timestamps.
            assert decompress(actual.read_bytes()) == decompress(expected.read_bytes())
        else:
            assert actual.read_bytes() == expected.read_bytes()


@pytest.mark.skipif(
    not os.environ.get("ORMOS_PAGEFIND_BINARY"), reason="requires pagefind-ormos"
)
def test_restore_records_only_for_changed_shard(
    tmp_path: Path,
    search_plan: Path,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """A clean runner fetches only the changed shard and reparses one article."""
    cache = tmp_path / "cache"
    _build(tmp_path / "seed", search_plan, cache=cache)
    remote = tmp_path / "remote"
    (cache / "pages").rename(remote)
    assert len(list(remote.rglob("*.page"))) == len(ARTICLES)
    restore = tmp_path / "restore.mjs"
    restore.write_text(
        """
        import { appendFileSync, cpSync } from "node:fs";
        import { basename, dirname, join } from "node:path";
        const root = dirname(process.argv[1]);
        const destination = process.argv[2];
        const group = basename(destination);
        appendFileSync(join(root, "downloads"), group + "\\n");
        cpSync(join(root, "remote", group), destination, { recursive: true });
        """,
        encoding="utf-8",
    )
    monkeypatch.setenv("ORMOS_PAGEFIND_RESTORE", str(restore))
    read_bytes = Path.read_bytes

    def no_html_read(path: Path) -> bytes:
        assert path.suffix != ".html", "Ormos must use the renderer's digest"
        return read_bytes(path)

    monkeypatch.setattr(Path, "read_bytes", no_html_read)
    body = "A new choice of mana."
    with caplog.at_level(logging.INFO, logger="ormos.search"):
        built = _build(
            tmp_path / "changed", search_plan, cache=cache, changed_body=body
        )
        _build(tmp_path / "same", search_plan, cache=cache, changed_body=body)
    assert (tmp_path / "downloads").read_text(encoding="utf-8").splitlines() == [
        "part-001"
    ]
    reports = [
        json.loads(msg.removeprefix("part-001: "))
        for msg in caplog.messages
        if msg.startswith("part-001: {")
    ]
    assert reports == [{"parsed_pages": 1, "reused_pages": 1}]
    fresh = _build(tmp_path / "fresh", search_plan, changed_body=body)
    assert _bundle_files(built) == _bundle_files(fresh)


def test_changed_article_only_changes_its_shard(
    tmp_path: Path, search_plan: Path
) -> None:
    """Keep other search shards identical after an article edit."""
    before = _bundle_files(_build(tmp_path / "before", search_plan))
    after = _bundle_files(
        _build(
            tmp_path / "after", search_plan, changed_body="An artifact taps for mana."
        )
    )

    changed = {
        path
        for path in before.keys() | after.keys()
        if before.get(path) != after.get(path)
    }
    assert {path.parts[0] for path in changed} == {"part-001"}


def test_search_uses_the_planned_page_order(tmp_path: Path, search_plan: Path) -> None:
    """Changing only the planned page order changes the shard's page numbers."""
    cache = tmp_path / "cache"
    before = _build(tmp_path / "before", search_plan, cache=cache)
    plan = json.loads(search_plan.read_text(encoding="utf-8"))
    plan["shards"][0]["paths"].reverse()
    search_plan.write_text(json.dumps(plan), encoding="utf-8")
    after = _build(tmp_path / "after", search_plan, cache=cache)

    entry = "part-001/pagefind-entry.json"
    assert (before / entry).read_bytes() != (after / entry).read_bytes()
    assert _bundle_files(before / "titles") == _bundle_files(after / "titles")


def test_search_reuses_only_unchanged_full_text_shards(
    tmp_path: Path, search_plan: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """Reuse matching inputs and reproduce the files from a fresh build."""
    cache = tmp_path / "cache"
    _build(tmp_path / "seed", search_plan, cache=cache)
    body = "An artifact taps for mana."
    with caplog.at_level(logging.INFO, logger="ormos.search"):
        reused = _build(tmp_path / "reuse", search_plan, changed_body=body, cache=cache)
    assert [msg for msg in caplog.messages if "Reused Pagefind shard" in msg] == [
        "Reused Pagefind shard part-002"
    ]
    fresh = _build(tmp_path / "fresh", search_plan, changed_body=body)
    assert _bundle_files(reused) == _bundle_files(fresh)

    damaged = cache / "part-002.zip"
    with ZipFile(damaged) as archive:
        key = archive.comment
    with ZipFile(damaged, "w") as archive:
        archive.comment = key
        archive.writestr(
            "pagefind-entry.json",
            json.dumps({"version": PAGEFIND_VERSION, "languages": []}),
        )
    caplog.clear()
    recovered = _build(
        tmp_path / "recovered", search_plan, changed_body=body, cache=cache
    )
    assert any(
        "Could not restore Pagefind shard part-002" in msg for msg in caplog.messages
    )
    assert _bundle_files(recovered) == _bundle_files(fresh)


def test_incomplete_shard_does_not_publish_checksums(tmp_path: Path) -> None:
    """Discard partially extracted files and hashes when a cache entry is invalid."""
    cache = tmp_path / "cache.zip"
    with ZipFile(cache, "w") as archive:
        archive.comment = b"matching key"
        archive.writestr("index/part.pf_index", "partial")
        archive.writestr("../unexpected", "invalid")
    index = tmp_path / "pagefind/part-001"
    digests = {}
    search = SearchIndex(tmp_path, output_digests=digests)
    assert search._restore_shard(cache, b"matching key", index, 1) is None
    assert not index.exists()
    assert not (index.parent / "unexpected").exists()
    assert not digests


def test_search_indexes_have_document_filters(tmp_path: Path) -> None:
    """Index filters for articles and events, and keep title search article-only."""
    article = Document.read(
        {
            "id": "lotus",
            "kind": "article",
            "path": "/en/articles/lotus",
            "title": "Black Lotus",
            "published": "2004-02-03",
            "authors": [
                {"slug": "alice", "name": "Alice Example"},
                {"slug": "bob", "name": "Bob Example"},
            ],
            "column_slug": "feature",
            "column": "Feature",
        }
    )
    undated = Document.read(
        {
            "id": "mox",
            "kind": "article",
            "path": "/en/articles/mox",
            "title": "Mox Sapphire",
            "published": "1969-12-31",
        }
    )
    event = Document.read(
        {
            "id": "finals",
            "kind": "event",
            "path": "/en/events/finals",
            "title": "Finals",
            "published": "2006-10-08",
        }
    )
    for document in (article, undated, event):
        source = ArticleSource(document, "Only articles can win the tournament.")
        write_new(site_file(tmp_path, document.path), source.render())

    SearchIndex(tmp_path).build(document for document in (article, undated, event))
    bundle = tmp_path / "pagefind" / "titles"
    assert json.loads((bundle / "shards.json").read_text(encoding="utf-8")) == {
        "en": ["/pagefind/titles/en-001/"]
    }
    fragments = {}
    for path in bundle.rglob("*.pf_fragment"):
        payload = decompress(path.read_bytes())
        assert payload.startswith(b"pagefind_dcd")
        fragment = json.loads(payload.removeprefix(b"pagefind_dcd"))
        fragments[fragment["url"]] = fragment
    assert set(fragments) == {article.path, undated.path}
    indexed = fragments[article.path]
    assert indexed["content"] == article.title
    assert indexed["meta"] == {"title": article.title}
    assert indexed["filters"] == {
        "author": ["alice", "bob"],
        "column": ["feature"],
        "year": ["2004"],
    }
    assert fragments[undated.path]["filters"]["year"] == ["undated"]

    full_text_filters = {}
    for path in bundle.parent.glob("part-*/fragment/*.pf_fragment"):
        payload = decompress(path.read_bytes()).removeprefix(b"pagefind_dcd")
        fragment = json.loads(payload)
        url = fragment["url"].removesuffix("/index.html").rstrip("/")
        full_text_filters[url] = fragment["filters"]
    assert full_text_filters == {
        article.path: indexed["filters"],
        undated.path: {"year": ["undated"]},
        event.path: {"year": ["2006"]},
    }

    dates = {article.path: article.published, event.path: event.published}
    write_search_order(tmp_path, dates)
    orders = json.loads((bundle.parent / "order/en.json").read_bytes())
    for path in bundle.parent.rglob("*.pf_fragment"):
        payload = decompress(path.read_bytes()).removeprefix(b"pagefind_dcd")
        fragment = json.loads(payload)
        url = fragment["url"].removesuffix("/index.html").rstrip("/")
        assert orders[path.stem] == [fragment["meta"]["title"], dates.get(url, "")]
