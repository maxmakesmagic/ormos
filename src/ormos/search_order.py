"""Write the metadata needed to sort results across Pagefind indexes."""

import json
from collections import defaultdict
from collections.abc import Mapping
from gzip import decompress
from pathlib import Path

from .paths import FileDigest, component, write_new


def write_search_order(
    output: Path,
    dates: Mapping[str, str],
    digests: dict[str, FileDigest] | None = None,
) -> None:
    """Write one sort lookup file per language without changing Pagefind shards."""
    pagefind = output / "pagefind"
    shards: dict[str, set[str]] = defaultdict(set)
    for source in (pagefind, pagefind / "titles", pagefind / "media"):
        manifest = source / "shards.json"
        if manifest.is_file():
            for language, paths in json.loads(manifest.read_bytes()).items():
                shards[language].update(paths)

    for language, paths in sorted(shards.items()):
        # Pagefind exposes the fragment's filename stem as the result ID.
        # An ID can refer to different pages in different shards.
        entries: dict[str, dict[str, tuple[str, str]]] = defaultdict(dict)
        for path in sorted(paths):
            directory = output / path.lstrip("/") / "fragment"
            for file in directory.glob(f"{component(language)}_*.pf_fragment"):
                data = file.read_bytes()
                if digests is not None:
                    key = file.relative_to(output).as_posix()
                    if key not in digests:
                        digests[key] = FileDigest.of(data)
                payload = decompress(data).removeprefix(b"pagefind_dcd")
                fragment = json.loads(payload)
                url = fragment["url"]
                canonical = url.removesuffix("/index.html").rstrip("/")
                title = fragment["meta"].get("title") or "Archived document"
                entries[file.stem][url] = (title, dates.get(canonical, ""))

        lookup = {
            identifier: next(iter(records.values())) if len(records) == 1 else records
            for identifier, records in entries.items()
        }
        write_new(
            pagefind / "order" / f"{language}.json",
            json.dumps(
                lookup, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            )
            + "\n",
        )
