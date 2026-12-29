"""Build the archive's language-specific search indexes with Pagefind."""

from __future__ import annotations

import json
import logging
import os
import platform
import re
import shutil
import subprocess
from collections import defaultdict
from collections.abc import Iterable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING, TypedDict
from zipfile import BadZipFile, ZipFile

from .paths import FileDigest, component, site_file, write_new

if TYPE_CHECKING:
    from .content import Document


logger = logging.getLogger(__name__)

PAGEFIND_VERSION = "1.6.0"
SEARCH_SHARD_BYTES = 512 * 1024 * 1024
SEARCH_SHARD_PAGES = 10_000
SEARCH_WORKERS = 2


class TitleRecord(TypedDict):
    """A page title and filters to index as a Pagefind custom record."""

    url: str
    content: str
    language: str
    meta: dict[str, str]
    filters: dict[str, list[str]]


class HTMLRecord(TypedDict):
    """A rendered page and the filters to add when indexing it."""

    id: str
    source_path: str
    html_sha256: str | None
    filters: dict[str, list[str]]


class SearchIndex:
    """Index the canonical documents already rendered in a site directory."""

    def __init__(
        self,
        output: Path,
        cache: Path | None = None,
        *,
        html_digests: Mapping[str, FileDigest] | None = None,
        output_digests: dict[str, FileDigest] | None = None,
    ) -> None:
        """Use the site output directory and an optional cache for full-text shards."""
        self.output = output
        self.cache = cache
        self.html_digests = html_digests or {}
        self.output_digests = output_digests
        self.binary = os.environ.get("ORMOS_PAGEFIND_BINARY")
        self.driver = (
            Path(__file__).with_name("pagefind.mjs").read_text(encoding="utf-8")
        )
        self.full_text_driver = (
            sha256(Path(self.binary).read_bytes()).hexdigest()
            if self.binary and cache is not None
            else self.driver
        )

    def build(
        self, documents: Iterable[Document], plan_path: Path | None = None
    ) -> None:
        """Build full-text and page-title indexes for each language."""
        documents = tuple(documents)
        searchable = {
            site_file(self.output, document.path): document
            for document in documents
            if not document.search_exclusion
        }
        search = self.output / "pagefind"
        # Validate the plan against every canonical page, even those we skip.
        html_shards = (
            self._planned_shards(documents, plan_path)
            if plan_path is not None
            else self._partition(searchable.values())
        )
        self._build_bundle(
            search,
            (
                (
                    name,
                    [
                        self._html_record(path, searchable[path])
                        for path in files
                        if path in searchable
                    ],
                )
                for name, files in html_shards
            ),
            copy_runtime=True,
        )
        self._build_bundle(search / "titles", self._title_shards(searchable.values()))

    def _html_record(self, path: Path, document: Document) -> HTMLRecord:
        """Use the digest of the final page, including any history links or set layout."""
        written = self.html_digests.get(document.path)
        digest = written.sha256 if written is not None else None
        if digest is None and self.cache is not None:
            # Callers can also index a directory rendered in a previous process.
            digest = sha256(path.read_bytes()).hexdigest()
        return HTMLRecord(
            id=document.id,
            source_path=path.relative_to(self.output).as_posix(),
            html_sha256=digest,
            filters=self._filter_values(document),
        )

    def _build_bundle(
        self,
        directory: Path,
        shards: Iterable[tuple[str, list[HTMLRecord] | list[TitleRecord]]],
        *,
        copy_runtime: bool = False,
    ) -> None:
        directory.mkdir()
        manifest: dict[str, list[str]] = defaultdict(list)
        cpus = os.cpu_count() or 1
        workers = min(SEARCH_WORKERS, cpus)
        threads = min(8, max(1, cpus // workers))
        first: Path | None = None
        # A planned shard can consist entirely of excluded pages.
        shards = ((name, sources) for name, sources in shards if sources)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            while batch := list(islice(shards, workers)):
                indexes = [directory / name for name, _ in batch]
                if first is None:
                    first = indexes[0]
                results = []
                for index, (_, sources) in zip(indexes, batch, strict=True):
                    logger.info(
                        "Indexing %s (%s documents)",
                        index.relative_to(self.output / "pagefind").as_posix(),
                        f"{len(sources):,}",
                    )
                    results.append(
                        pool.submit(self._build_shard, index, sources, threads)
                    )
                for index, result in zip(indexes, results, strict=True):
                    for language in result.result():
                        path = index.relative_to(self.output).as_posix()
                        manifest[language].append(f"/{path}/")

        if copy_runtime and first is not None:
            for name in ("pagefind.js", "pagefind-worker.js"):
                shutil.copyfile(first / name, directory / name)
        write_new(
            directory / "shards.json", json.dumps(manifest, sort_keys=True) + "\n"
        )

    @staticmethod
    def document_filters(document: Document) -> dict[str, dict[str, str]]:
        """Return the filter values and display labels for an archived document."""
        year = str(document.year or "undated")
        filters = {
            "author": {person.slug: person.name for person in document.authors},
            "year": {year: "Undated" if year == "undated" else year},
        }
        if document.column_slug:
            filters["column"] = {document.column_slug: document.column}
        return filters

    @staticmethod
    def _filter_values(document: Document) -> dict[str, list[str]]:
        return {
            field: list(options)
            for field, options in SearchIndex.document_filters(document).items()
        }

    @staticmethod
    def _title_shards(
        documents: Iterable[Document],
    ) -> Iterator[tuple[str, list[TitleRecord]]]:
        pages: dict[str, list[Document]] = defaultdict(list)
        for document in documents:
            if document.in_title_search:
                pages[component(document.lang.lower())].append(document)
        for language, records in sorted(pages.items()):
            ordered = iter(sorted(records, key=lambda document: document.path))
            number = 1
            while batch := list(islice(ordered, SEARCH_SHARD_PAGES)):
                title_records: list[TitleRecord] = []
                for document in batch:
                    title_records.append(
                        {
                            "url": document.path,
                            "content": document.title,
                            "language": language,
                            "meta": {"title": document.title},
                            "filters": SearchIndex._filter_values(document),
                        }
                    )
                yield f"{language}-{number:03}", title_records
                number += 1

    def _partition(
        self, documents: Iterable[Document]
    ) -> Iterator[tuple[str, list[Path]]]:
        # Keep documents in the same language together to reduce browser requests.
        ordered = sorted(
            documents, key=lambda document: (document.lang.lower(), document.path)
        )
        number = 1
        sources: list[Path] = []
        total_bytes = 0
        for document in ordered:
            html = site_file(self.output, document.path)
            size = html.stat().st_size
            if sources and (
                total_bytes + size > SEARCH_SHARD_BYTES
                or len(sources) == SEARCH_SHARD_PAGES
            ):
                yield f"part-{number:03}", sources
                number += 1
                sources = []
                total_bytes = 0
            sources.append(html)
            total_bytes += size
        if sources:
            yield f"part-{number:03}", sources

    def _planned_shards(
        self, documents: Iterable[Document], path: Path
    ) -> Iterator[tuple[str, list[Path]]]:
        plan = json.loads(path.read_text(encoding="utf-8"))
        if (
            not isinstance(plan, dict)
            or plan.get("version") != 1
            or plan.get("pagefind_version") != PAGEFIND_VERSION
            or not isinstance(plan.get("shards"), list)
        ):
            raise ValueError(f"Unsupported search plan in {path}")

        expected = {document.path for document in documents}
        seen: set[str] = set()
        shards = []
        previous = 0
        for shard in plan["shards"]:
            if not isinstance(shard, dict) or not isinstance(shard.get("name"), str):
                # The CLI reports invalid plan data through ValueError.
                raise ValueError(f"Invalid search shard in {path}")  # noqa: TRY004
            name = shard["name"]
            match = re.fullmatch(r"part-([0-9]{3,})", name)
            if match is None:
                raise ValueError(f"Invalid search shard name {name!r} in {path}")
            number = int(match[1])
            if number <= previous or name != f"part-{number:03}":
                raise ValueError(f"Unordered search shard name {name!r} in {path}")
            members = shard.get("paths")
            if not isinstance(members, list) or not members:
                raise ValueError(f"Search shard {name} has no members")
            for member in members:
                if (
                    not isinstance(member, str)
                    or member not in expected
                    or member in seen
                ):
                    raise ValueError(
                        f"Unexpected or repeated search path {member!r} in {path}"
                    )
                seen.add(member)
            shards.append((name, members))
            previous = number

        if seen != expected:
            raise ValueError(
                f"Search plan is missing {len(expected - seen):,} canonical paths in {path}"
            )
        for name, members in shards:
            # Pagefind assigns page numbers in the order recorded in the plan.
            yield name, [site_file(self.output, member) for member in members]

    def _build_shard(
        self, index: Path, sources: list[HTMLRecord] | list[TitleRecord], threads: int
    ) -> list[str]:
        binary = self.binary if "source_path" in sources[0] else None
        inputs = json.dumps(sources)
        cache, key = self._shard_cache(
            index, sources, threads, self.full_text_driver, inputs
        )
        if (
            cache is not None
            and (languages := self._restore_shard(cache, key, index, len(sources)))
            is not None
        ):
            logger.info("Reused Pagefind shard %s", index.name)
            return languages

        index.mkdir()
        environment = {**os.environ, "RAYON_NUM_THREADS": str(threads)}
        # Do not let inherited overrides change the cached index settings.
        for override in (
            "PAGEFIND_BINARY_PATH",
            "PAGEFIND_EXTENDED_BINARY_PATH",
            "PAGEFIND_UNSTABLE_INDEX_CHUNK_SIZE",
            "npm_config_arch",
        ):
            environment.pop(override, None)
        if binary:
            environment["TOKIO_WORKER_THREADS"] = str(threads)
            command = [binary, "build", str(self.output), str(index)]
            if cache is not None:
                pages = cache.parent / "pages" / index.name
                # A finished ZIP hit returns before we request any page records.
                if restore := environment.get("ORMOS_PAGEFIND_RESTORE"):
                    restored = subprocess.run(
                        ["node", restore, str(pages)], check=False
                    )
                    if restored.returncode:
                        logger.warning(
                            "Could not restore page records for %s", index.name
                        )
                command.extend(["--page-cache", str(pages)])
        else:
            # Resolve Pagefind from the checkout even when Python is installed elsewhere.
            command = [
                "node",
                "--input-type=module",
                "--eval",
                self.driver,
                "--",
                str(self.output),
                str(index),
            ]
        result = subprocess.run(
            command,
            env=environment,
            input=inputs,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            check=False,
        )
        level = logging.ERROR if result.returncode else logging.INFO
        for line in result.stdout.splitlines():
            if line.strip():
                logger.log(level, "%s: %s", index.name, line)
        if result.returncode:
            raise ValueError(
                f"Pagefind failed for {index.name} (exit {result.returncode})"
            )

        languages = self._shard_languages(index, len(sources))
        if cache is not None:
            self._save_shard(cache, key, index)
        return languages

    def _shard_cache(
        self,
        index: Path,
        sources: list[HTMLRecord] | list[TitleRecord],
        threads: int,
        driver: str,
        inputs: str,
    ) -> tuple[Path | None, bytes]:
        if self.cache is None or not sources or "source_path" not in sources[0]:
            return None, b""
        digest = sha256(
            f"{PAGEFIND_VERSION}\0{platform.system()}\0{platform.machine()}\0{threads}\0".encode()
        )
        digest.update(driver.encode())
        digest.update(b"\0")
        # The ordered manifest includes each page's digest, path, ID and filters.
        digest.update(inputs.encode())
        return self.cache / f"{index.name}.zip", digest.digest()

    def _restore_shard(
        self, cache: Path, key: bytes, index: Path, count: int
    ) -> list[str] | None:
        if not cache.is_file():
            return None
        try:
            with ZipFile(cache) as archive:
                if archive.comment != key:
                    return None
                restored = {}
                if self.output_digests is None:
                    archive.extractall(index)
                else:
                    prefix = index.relative_to(self.output).as_posix() + "/"
                    for member in archive.infolist():
                        # The cache writer stores only regular files below this shard.
                        parts = [component(p) for p in member.filename.split("/")]
                        path = index.joinpath(*parts)
                        path.parent.mkdir(parents=True, exist_ok=True)
                        with archive.open(member) as src, path.open("xb") as dst:
                            restored[prefix + member.filename] = FileDigest.copy(
                                src, dst
                            )
            languages = self._shard_languages(index, count)
            if self.output_digests is not None:
                # A failed restore is discarded before Pagefind rebuilds this shard.
                self.output_digests.update(restored)
            return languages
        except (
            BadZipFile,
            KeyError,
            OSError,
            RuntimeError,
            TypeError,
            ValueError,
        ) as error:
            shutil.rmtree(index, ignore_errors=True)
            logger.warning("Could not restore Pagefind shard %s: %s", index.name, error)
            return None

    def _save_shard(self, cache: Path, key: bytes, index: Path) -> None:
        try:
            cache.parent.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=cache.parent) as temp:
                pending = Path(temp) / cache.name
                with ZipFile(pending, "x") as archive:
                    archive.comment = key
                    for file in index.rglob("*"):
                        if not file.is_file():
                            continue
                        name = file.relative_to(index).as_posix()
                        if self.output_digests is None:
                            archive.write(file, name)
                        else:
                            with file.open("rb") as src, archive.open(name, "w") as dst:
                                self.output_digests[
                                    file.relative_to(self.output).as_posix()
                                ] = FileDigest.copy(src, dst)
                pending.replace(cache)
        except OSError as error:
            logger.warning("Could not save Pagefind shard %s: %s", index.name, error)

    @staticmethod
    def _shard_languages(index: Path, count: int) -> list[str]:
        entry = json.loads((index / "pagefind-entry.json").read_text(encoding="utf-8"))
        if entry["version"] != PAGEFIND_VERSION:
            raise ValueError(
                f"Search shard {index.name} used Pagefind {entry['version']}"
            )
        languages = entry["languages"]
        if not isinstance(languages, dict):
            raise ValueError(  # noqa: TRY004
                f"Invalid language metadata for Pagefind shard {index.name}"
            )
        indexed = sum(language["page_count"] for language in languages.values())
        if indexed != count:
            raise ValueError(
                f"Search shard {index.name} indexed {indexed} of {count} documents"
            )
        return list(languages)
