"""Build a static archive site from Markdown and its companion data."""

import argparse
import gzip
import logging
import os
from dataclasses import dataclass, replace
from itertools import chain
from multiprocessing import get_context
from pathlib import Path
from shutil import copyfile, copyfileobj, copytree
from tempfile import TemporaryDirectory
from time import perf_counter

from msgspec import msgpack

from .card_links import CARD_PREVIEW_SCRIPT, CardLinks
from .column_links import column_urls
from .content import (
    ASSOCIATED_PAGES_SCRIPT,
    SAMPLE_HAND_SCRIPT,
    Document,
    render_document,
)
from .duelist import Duelist
from .editions import link_editions
from .flash import FlashLibrary, FlashReferences
from .histories import write_histories
from .html import (
    FLASH_ROUTE,
    FLASH_SCRIPT,
    MEDIA_ROUTE,
    MINISITES_ROUTE,
    PODCAST_ROUTE,
    SETS_ROUTE,
    STORY_DIRECTORIES,
    render_page,
)
from .html_cache import HtmlCache
from .media_links import MEDIA_NOT_FOUND_ROUTE, MEDIA_NOT_FOUND_SCRIPT, MediaLinks
from .media_search import MediaSearchIndex, MediaSearchRecord
from .paths import FileDigest, read_json_lines
from .podcasts import PodcastLibrary
from .profiles import read_author_profiles
from .sealed_decks import SealedDecks
from .search import SearchIndex
from .search_order import write_search_order
from .sets import SET_MINISITES, SetCollection
from .site import Site
from .sitemap import Sitemap
from .story import story_urls
from .upload_plan import BuildInventory
from .url_lookup import URL_LOOKUP_ROUTE, URL_LOOKUP_SCRIPT, write_url_lookup
from .videos import VIDEO_SCRIPT, VideoLibrary

ASSETS = Path(__file__).with_name("assets")
SITE_ASSETS = (
    "archive.css",
    "history.css",
    "history-search.js",
    "sets.css",
    "minisite.css",
    "oasis.css",
    "oasis.js",
    "oracle.css",
    "mirrodin.css",
    "mirrodin.js",
    "mirrodin-lands.css",
    "mirrodin-lands.js",
    "mirrodin-reports.js",
    "mirrodin-words.json",
    "duelist.css",
    "planeswalkers.css",
    "sets.js",
    "column-sort.js",
    "crossword.css",
    "word-puzzle.js",
    "crossword.js",
    "acrostic.js",
    "ormos-home-preview.png",
    "ormos-mark.svg",
    "ormos-wordmark.svg",
    "random-article.js",
    "search.js",
    ASSOCIATED_PAGES_SCRIPT,
    MEDIA_NOT_FOUND_SCRIPT,
    CARD_PREVIEW_SCRIPT,
    SAMPLE_HAND_SCRIPT,
    URL_LOOKUP_SCRIPT,
)
URL_MAPS = ("wizards-urls.csv.gz", "wizards-urls.csv", "wizards-urls.jsonl")
logger = logging.getLogger(__name__)
_worker_flash: FlashReferences | None = None
_worker_media_links: MediaLinks | None = None
_worker_card_links: CardLinks | None = None
_worker_sealed_pools: dict[str, dict] | None = None


def _init_render_worker(
    flash: FlashReferences | None,
    media_links: MediaLinks,
    card_links: CardLinks,
    sealed_pools: dict[str, dict],
) -> None:
    global _worker_flash, _worker_media_links, _worker_card_links, _worker_sealed_pools
    _worker_flash = flash
    _worker_media_links = media_links
    _worker_card_links = card_links
    _worker_sealed_pools = sealed_pools


def _render_archive_document(
    job: tuple[Path, Path, Path],
) -> tuple[Document, FileDigest]:
    return render_document(
        *job,
        flash=_worker_flash,
        media_links=_worker_media_links,
        card_links=_worker_card_links,
        sealed_pools=_worker_sealed_pools,
    )


@dataclass(frozen=True, slots=True)
class BuildResult:
    """Counts of documents and redirects in the generated site."""

    documents: int
    redirects: int


@dataclass(frozen=True, slots=True)
class ArchiveBuilder:
    """Own the input paths and settings for one complete site build."""

    source: Path
    data: Path
    output: Path
    jobs: int
    pagefind_cache: Path | None = None
    require_direct_downloads: bool = False
    html_cache: Path | None = None
    inventory: Path | None = None
    search_input: Path | None = None

    def build(self) -> BuildResult:
        """Render the archive and publish the output after indexing succeeds."""
        source = self.source.resolve()
        data = self.data.resolve()
        output = self.output.resolve()
        cache = (
            self.pagefind_cache.resolve() if self.pagefind_cache is not None else None
        )
        content = source / "content"
        if not content.is_dir():
            raise ValueError(f"Expected a content directory in {source}")
        if not data.is_dir():
            raise ValueError(f"Expected an archive data directory at {data}")
        if self.jobs < 1:
            raise ValueError("Use at least one rendering process")
        for directory in (source, data):
            if (
                output == directory
                or directory in output.parents
                or output in directory.parents
            ):
                raise ValueError(
                    "The site destination must be separate from the inputs"
                )
        if output.exists() or self.output.is_symlink():
            raise FileExistsError(f"Destination already exists: {self.output}")
        if cache is not None and (cache == output or output in cache.parents):
            raise ValueError("The Pagefind cache must be outside the site destination")
        if self.inventory is not None:
            inventory = self.inventory.resolve()
            if inventory == output or output in inventory.parents:
                raise ValueError("The inventory must be outside the site destination")
            if inventory.exists() or self.inventory.is_symlink():
                raise FileExistsError(
                    f"Inventory file already exists: {self.inventory}"
                )

        if self.search_input is not None:
            target = self.search_input.resolve()
            if target == output or output in target.parents:
                raise ValueError("Search input must be outside the site destination")
            if target.exists() or self.search_input.is_symlink():
                raise FileExistsError(
                    f"Search input already exists: {self.search_input}"
                )

        if self.html_cache is not None:
            directory = self.html_cache.resolve()
            if directory == output or output in directory.parents:
                raise ValueError("The HTML cache must be outside the site destination")

        files = sorted(content.rglob("*.md"))
        if not files:
            raise ValueError(f"No Markdown documents in {content}")
        library = VideoLibrary.read(data)
        flash = FlashLibrary.read(data)
        podcasts = PodcastLibrary.read(data)
        collection = SetCollection.read(source)
        duelist = Duelist.read(source)
        pages = (
            collection.urls
            | story_urls(content)
            | column_urls(content, data)
            | duelist.urls
        )
        media_links = replace(
            MediaLinks.read(data, page_urls=pages),
            require_direct_downloads=self.require_direct_downloads,
        )
        card_links = CardLinks.read(data)
        sealed_decks = SealedDecks.read(data)
        event_names_path = data / "event-names.jsonl"
        event_names = (
            {row["code"]: row["name"] for row in read_json_lines(event_names_path)}
            if event_names_path.is_file()
            else {}
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(
            prefix=f".{output.name}-", dir=output.parent
        ) as staging_directory:
            media_search = MediaSearchIndex(Path(staging_directory))
            media_records = media_search.records(library, podcasts)
            site = Site(
                Path(staging_directory),
                event_names,
                read_author_profiles(data),
                flash=flash.references() if flash.items else None,
            )
            records = (
                BuildInventory(site.output) if self.inventory is not None else None
            )
            self._copy_assets(site.output, library, flash, podcasts, records)
            self._render_documents(
                site,
                files,
                site.flash,
                replace(media_links, video_pages=library.article_links()),
                card_links,
                sealed_decks.by_article(),
            )
            link_editions(
                site.output, site.entries, data / "redirects.jsonl", site.html_digests
            )
            write_histories(site.output, site.entries.values(), site.html_digests)
            sealed_paths = sealed_decks.write(site)
            if sealed_paths:
                copytree(
                    ASSETS / "sealed-deck",
                    site.output / "assets/sealed-deck",
                    copy_function=records.copy if records else copyfile,
                )
            minisites = site.standalone_pages(source / "sites", media_links, card_links)
            minisites.extend(
                (entry.path, entry.title)
                for entry in site.entries.values()
                if entry.kind == "story" and entry.path in STORY_DIRECTORIES
            )
            if duelist.issues:
                duelist.write(site, media_links, card_links)
                minisites.append(("/the-duelist", "The Duelist"))
            minisites.extend(
                (path, title)
                for path, (title, _) in SET_MINISITES.items()
                if path in collection.urls.values()
            )
            minisites.sort()
            collection.write(site, media_links, card_links)
            site.navigation(
                library,
                flash,
                podcasts,
                minisites=minisites,
                set_count=len(collection.releases),
            )
            site.page(
                MEDIA_NOT_FOUND_ROUTE,
                render_page(
                    "media-not-found.html",
                    "Media not found",
                    MEDIA_NOT_FOUND_ROUTE,
                    script=f"/assets/{MEDIA_NOT_FOUND_SCRIPT}",
                ),
            )
            self._add_redirects(site, data, media_records)
            self._add_url_lookup(site, data, pages | site.standalone_urls)
            Sitemap(site.output).write(
                chain(
                    ("/", MEDIA_ROUTE, MINISITES_ROUTE, URL_LOOKUP_ROUTE),
                    (SETS_ROUTE,) if collection.releases else (),
                    (page.path for item in collection.releases for page in item.pages),
                    (page.path for page in site.site_pages),
                    sealed_paths,
                    (document.path for document in site.entries.values()),
                    (video.path for video in library.videos),
                    (FLASH_ROUTE,) if flash.items else (),
                    (item.path for item in flash.items),
                    (PODCAST_ROUTE,) if podcasts.episodes else (),
                    (episode.path for episode in podcasts.episodes),
                )
            )
            plan = data / "search-plan.json"
            searchable = site.search_documents()
            digests = records.digests if records else None
            SearchIndex(
                site.output,
                cache,
                html_digests=site.html_digests,
                output_digests=digests,
            ).build(searchable, plan if plan.is_file() else None)
            if media_records:
                media_search.build(media_records)
            dates = {
                document.path: document.published
                if document.duelist_issue
                else document.publication_key
                for document in searchable
                if document.year is not None
            }
            dates.update(
                (record.url, record.published)
                for record in media_records
                if record.published
            )
            write_search_order(site.output, dates, digests)
            if self.search_input is not None:
                self.search_input.parent.mkdir(parents=True, exist_ok=True)
                with self.search_input.open("xb") as stream:
                    stream.write(msgpack.encode((searchable, media_records)))
            if records is not None and self.inventory is not None:
                records.write(
                    self.inventory,
                    site.html_digests,
                    {
                        path: redirect.target
                        for path, redirect in site.redirects.items()
                    },
                )
            if output.exists() or output.is_symlink():
                raise FileExistsError(f"Destination already exists: {output}")
            site.output.rename(output)
        return BuildResult(len(site.entries), len(site.redirects))

    def _render_documents(
        self,
        site: Site,
        files: list[Path],
        flash: FlashReferences | None,
        media_links: MediaLinks,
        card_links: CardLinks,
        sealed_pools: dict[str, dict],
    ) -> None:
        content = self.source.resolve() / "content"
        results: dict[Path, tuple[Document, FileDigest]] = {}
        cache = None
        if self.html_cache is not None:
            start = perf_counter()
            cache = HtmlCache(
                self.html_cache.resolve(),
                content,
                flash,
                media_links,
                card_links,
                sealed_pools,
            )
            for source in files:
                if hit := cache.restore(source, site.output):
                    results[source] = hit
            logger.info(
                "Restored %s of %s HTML documents in %.1fs",
                f"{len(results):,}",
                f"{len(files):,}",
                perf_counter() - start,
            )

        missing = [file for file in files if file not in results]
        if missing:
            start = perf_counter()
            jobs = ((file, content, site.output) for file in missing)
            # Recycle processes because the Markdown converter retains native memory.
            with get_context("spawn").Pool(
                self.jobs,
                initializer=_init_render_worker,
                initargs=(flash, media_links, card_links, sealed_pools),
                maxtasksperchild=32,
            ) as pool:
                rendered = pool.imap(_render_archive_document, jobs, chunksize=8)
                for count, (source, result) in enumerate(
                    zip(missing, rendered, strict=True), 1
                ):
                    results[source] = result
                    if cache is not None:
                        cache.save(source, site.output, result[0])
                    if count % 10_000 == 0:
                        logger.info("Rendered %s documents", f"{count:,}")
            logger.info(
                "Rendered %s HTML documents in %.1fs",
                f"{len(missing):,}",
                perf_counter() - start,
            )

        # Keep the original order even when only some documents were restored.
        for source in files:
            document, digest = results[source]
            site.add_document(document)
            site.html_digests[document.path] = digest

    @staticmethod
    def _copy_assets(
        output: Path,
        library: VideoLibrary,
        flash: FlashLibrary,
        podcasts: PodcastLibrary,
        records: BuildInventory | None,
    ) -> None:
        destination = output / "assets"
        destination.mkdir()
        names = (
            (*SITE_ASSETS, VIDEO_SCRIPT)
            if library.videos or podcasts.episodes
            else SITE_ASSETS
        )
        copy = records.copy if records else copyfile
        for name in names:
            copy(ASSETS / name, destination / name)
        for folder in ("mana", "spectral"):
            copytree(ASSETS / folder, destination / folder, copy_function=copy)
        if flash.items:
            copy(ASSETS / FLASH_SCRIPT, destination / FLASH_SCRIPT)
            flash.write_assets(
                destination, Path.cwd() / "node_modules/@ruffle-rs/ruffle", copy=copy
            )

    @staticmethod
    def _add_redirects(
        site: Site, data: Path, media_records: tuple[MediaSearchRecord, ...] = ()
    ) -> None:
        """Build search filters from directory aliases before redirecting old searches."""
        source = data / "redirects.jsonl"
        pending = []
        if source.is_file():
            for record in read_json_lines(source):
                kind = record.get("kind") or "old-path"
                if kind == "old-repo-path":
                    continue
                target = record["target"]
                if target in site.paths:
                    site.redirect(record["path"], target, kind)
                else:
                    pending.append((record["path"], target, kind))
        site.search_navigation(media_records)
        for path, target, kind in pending:
            site.redirect(path, target, kind)
        for document in site.entries.values():
            site.redirect(f"/id/{document.id}", document.path, "permanent-id")
        site.write_redirects(site.output / "redirects.jsonl")

    @staticmethod
    def _add_url_lookup(
        site: Site, data: Path, page_urls: dict[str, str] | None = None
    ) -> None:
        maps = [data / name for name in URL_MAPS if (data / name).is_file()]
        if len(maps) > 1:
            raise ValueError("The archive data directory has multiple Wizards URL maps")
        published = None
        if maps:
            mapping = maps[0]
            published = site.output / mapping.name.removesuffix(".gz")
            if mapping.suffix == ".gz":
                with gzip.open(mapping, "rb") as source, published.open("xb") as output:
                    copyfileobj(source, output)
            else:
                copyfile(mapping, published)
        site.page(
            URL_LOOKUP_ROUTE,
            render_page(
                "url-lookup.html",
                "Find by URL",
                URL_LOOKUP_ROUTE,
                script=f"/assets/{URL_LOOKUP_SCRIPT}",
            ),
        )
        write_url_lookup(site, published, page_urls=page_urls)


def main() -> None:
    """Read command-line arguments and build the archive site."""
    current_dir = Path.cwd()

    parser = argparse.ArgumentParser(
        description="Build the Ormos archive as a static site."
    )
    parser.add_argument(
        "--source", type=Path, default=current_dir, help="Checkout containing content/"
    )
    parser.add_argument(
        "--data",
        type=Path,
        help="Archive data directory (defaults to data/ in the checkout)",
    )
    parser.add_argument("--output", type=Path, required=True, help="New site directory")
    parser.add_argument(
        "--inventory", type=Path, help="Write a deployment inventory outside the site"
    )
    parser.add_argument(
        "--require-direct-downloads",
        action="store_true",
        help="Fail if a Wizards or Wayback download still needs an Ormos file URL",
    )
    parser.add_argument(
        "--search-input",
        type=Path,
        help="Save searchable page metadata and transcripts for the SQLite index",
    )
    parser.add_argument(
        "--html-cache", type=Path, help="Directory for reusable Markdown pages"
    )
    parser.add_argument(
        "--pagefind-cache", type=Path, help="Directory for reusable Pagefind shards"
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=min(8, os.cpu_count() or 1),
        help="Number of rendering processes",
    )
    args = parser.parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )
    builder = ArchiveBuilder(
        args.source,
        args.data or args.source / "data",
        args.output,
        args.jobs,
        args.pagefind_cache,
        require_direct_downloads=args.require_direct_downloads,
        html_cache=args.html_cache,
        inventory=args.inventory,
        search_input=args.search_input,
    )
    try:
        result = builder.build()
    except (OSError, ValueError) as error:
        parser.error(str(error))
    logger.info(
        "Built %s documents and %s redirects.",
        f"{result.documents:,}",
        f"{result.redirects:,}",
    )
