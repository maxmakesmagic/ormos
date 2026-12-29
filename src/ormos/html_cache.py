"""Reuse rendered Markdown documents before the site adds navigation between versions."""

from __future__ import annotations

import logging
import os
import subprocess
import sys
import zlib
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
from tempfile import NamedTemporaryFile

from msgspec import DecodeError, msgpack

from .card_links import CardLinks
from .content import Document
from .flash import FlashReferences
from .media_links import MediaLinks
from .paths import FileDigest, site_file, write_html

logger = logging.getLogger(__name__)
_PACKAGE = Path(__file__).parent
_DECODER = msgpack.Decoder(tuple[Document, str, bytes])


def _blobs(content: Path) -> dict[bytes, bytes]:
    """Use Git's object IDs for tracked files that still match the index."""
    try:
        changed = subprocess.check_output(
            ["git", "diff-files", "--relative", "--name-only", "-z", "--", "."],
            cwd=content,
            stderr=subprocess.DEVNULL,
        )
        tracked = subprocess.check_output(
            ["git", "ls-files", "--stage", "-z", "--", "."],
            cwd=content,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return {}

    dirty = set(changed.split(b"\0"))
    blobs = {}
    for row in tracked.split(b"\0"):
        if row:
            attributes, name = row.split(b"\t", 1)
            mode, blob, stage = attributes.split()
            if mode.startswith(b"100") and stage == b"0" and name not in dirty:
                blobs[name] = blob
    return blobs


def _renderer() -> bytes:
    """Include the renderer, templates and library versions used for this build."""
    packages = ("cmarkgfm", "jinja2", "markupsafe", "msgspec", "nh3", "pyyaml", "tomli")
    digest = sha256(
        msgpack.encode((sys.version_info[:3], [version(p) for p in packages]))
    )
    files = [
        *_PACKAGE.glob("*.py"),
        _PACKAGE / "config.toml",
        *(_PACKAGE / "templates").rglob("*.html"),
    ]
    for path in sorted(files):
        digest.update(
            msgpack.encode((path.relative_to(_PACKAGE).as_posix(), path.read_bytes()))
        )
    return digest.digest()


class HtmlCache:
    """Keep one replaceable record per Markdown path outside the published site."""

    def __init__(
        self,
        directory: Path,
        content: Path,
        flash: FlashReferences | None,
        links: MediaLinks,
        cards: CardLinks,
        pools: dict[str, dict],
    ) -> None:
        """Bind a cache to this checkout and its resolved article inputs."""
        self.directory = directory
        self.content = content
        self.links = links
        self.pools = pools
        self.blobs = _blobs(content)
        # Use the resolved maps. Story, column and set URLs can originate outside data/.
        self.shared = sha256(
            msgpack.encode(
                (
                    _renderer(),
                    links.require_direct_downloads,
                    sorted(links.missing),
                    sorted(links.recovered.items()),
                    sorted(links.page_urls.items()),
                    sorted(links.gatherer.items()),
                    cards.catalogue,
                    flash.items if flash else None,
                )
            )
        ).digest()

    def _specific(self, doc: Document) -> bytes:
        """A new scan or video belongs only to the articles that reference it."""
        return sha256(
            msgpack.encode(
                (
                    self.links.inline_images.get(doc.path),
                    self.links.video_pages.get(doc.id),
                    self.pools.get(doc.id),
                )
            )
        ).digest()

    def _entry(self, source: Path) -> tuple[Path, bytes]:
        name = os.fsencode(source.relative_to(self.content).as_posix())
        slot = sha256(name).digest()
        blob = self.blobs.get(name) or sha256(source.read_bytes()).digest()
        key = sha256(self.shared + slot + blob).digest()
        return self.directory / slot[:1].hex() / f"{slot.hex()}.page", key

    def restore(self, source: Path, output: Path) -> tuple[Document, FileDigest] | None:
        """Write a verified hit into fresh output. Missing or damaged records are misses."""
        path, key = self._entry(source)
        try:
            data = path.read_bytes()
            signature, payload = data[:32], data[32:]
            if sha256(key + payload).digest() != signature:
                return None
            document, html, specific = _DECODER.decode(zlib.decompress(payload))
            if specific != self._specific(document):
                return None
            target = site_file(output, document.path)
        except (OSError, DecodeError, zlib.error, ValueError):
            return None
        # Never swallow an output error, including a collision with another page.
        return document, write_html(target, html)

    def save(self, source: Path, output: Path, document: Document) -> None:
        """Save the original article before the history pass rewrites its HTML."""
        path, key = self._entry(source)
        html = site_file(output, document.path).read_bytes().decode("utf-8")
        payload = zlib.compress(
            msgpack.encode((document, html, self._specific(document))), 1
        )
        pending = None
        try:
            path.parent.mkdir(exist_ok=True, parents=True)
            with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
                pending = Path(tmp.name)
                tmp.write(sha256(key + payload).digest())
                tmp.write(payload)
            pending.replace(path)
        except OSError as error:
            logger.warning("Could not cache %s: %s", source, error)
            if pending is not None:
                pending.unlink(missing_ok=True)
