"""Build the set directory, product pages and their historical minisites."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from itertools import groupby
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import urlsplit

from .content import ArticleSource, read_page, web_url
from .html import SETS_ROUTE, render_page
from .paths import component, route

if TYPE_CHECKING:
    from .card_links import CardLinks
    from .media_links import MediaLinks
    from .site import Site


SET_MINISITES = {
    f"{SETS_ROUTE}/mirage/minisite/oasis": ("Mirage: Oasis", "oasis.html"),
    f"{SETS_ROUTE}/visions/minisite/oracle": ("Visions: The Oracle", "oracle.html"),
    f"{SETS_ROUTE}/scars-of-mirrodin/minisite": ("Scars of Mirrodin", "mirrodin.html"),
}


def _check_url(url: str) -> None:
    if not web_url(url):
        route(urlsplit(url).path)
        if not url.startswith("/") or url.startswith("//"):
            raise ValueError(f"Unsafe set link: {url!r}")


@dataclass(frozen=True, slots=True)
class SetPage:
    """A distinct page published by Wizards for a release."""

    path: str
    label: str
    markdown: str
    source: dict
    aliases: list[tuple[str, str]]
    layout: dict | None = None
    article: str = ""
    search_article: str = ""

    @staticmethod
    def _aliases(urls: list[str]) -> list[tuple[str, str]]:
        return [(url, urlsplit(url).fragment) for url in urls]

    @classmethod
    def from_content(cls, path: str, data: dict, body: str) -> SetPage:
        """Keep original coordinates and links without running historical scripts."""
        source = data["source"]
        if not web_url(source["url"]) or (
            "wayback_url" in source and not web_url(source["wayback_url"])
        ):
            raise ValueError(f"Invalid set source at {path}")
        layout = data.get("layout")
        if not body.strip() and not layout:
            raise ValueError(f"Missing set page content at {path}")
        if layout:
            for image in layout["images"]:
                _check_url(image["src"])
            for link in layout.get("areas", []):
                _check_url(link["href"])
                if hover := link.get("hover"):
                    _check_url(hover)
        aliases = list(data.get("aliases", []))
        if not source.get("dated_only"):
            aliases.append(source["url"])
        elif not source.get("wayback_url"):
            raise ValueError(f"Missing dated capture at {path}")
        if replay := source.get("wayback_url"):
            aliases.append(replay)
        destinations = cls._aliases(aliases)
        for fragment, capture in data.get("sections", {}).items():
            for key in ("url", "wayback_url"):
                if url := capture.get(key):
                    if not web_url(url):
                        raise ValueError(f"Invalid section source at {path}")
                    destinations.append((url, fragment))
        return cls(
            path,
            data.get("label", "Product page"),
            body,
            source,
            destinations,
            layout,
            search_article=route(data["search_article"])
            if "search_article" in data
            else "",
        )

    @classmethod
    def from_article(
        cls, path: str, article: str, content: Path, aliases: list[str]
    ) -> SetPage:
        """Reuse the archived text, including corrections made after import."""
        entry = ArticleSource.read(content / f"{route(article)[1:]}.md", content)
        if entry.document.path != article:
            raise ValueError(f"Incorrect archive path for {path}")
        source = {
            "url": entry.source_url if web_url(entry.source_url) else "",
            "wayback_url": entry.wayback_url if web_url(entry.wayback_url) else "",
        }
        aliases = [*aliases, *(url for url in source.values() if url)]
        if "/web/" in source["wayback_url"]:
            stamp = entry.wayback_url.split("/web/", 1)[1][:8]
            if stamp.isdigit():
                source["captured_at"] = f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:]}"
        return cls(
            path,
            "Card Set Archive",
            entry.markdown,
            source,
            cls._aliases(aliases),
            article=article,
        )


@dataclass(frozen=True, slots=True)
class Release:
    """Group the different pages for one set under a single directory entry."""

    path: str
    title: str
    released: str
    code: str
    category: str
    art: str
    thumb: str
    art_type: str
    related: list[dict]
    pages: list[SetPage]

    @classmethod
    def read(cls, directory: Path, content: Path) -> Release:
        """Read the main page and any companion pages below its directory."""
        path = f"{SETS_ROUTE}/{component(directory.name)}"
        index = directory / "index.md"
        data, body = read_page(index)
        released = str(data.get("released", ""))
        try:
            day = date.fromisoformat(
                released + "-01" if len(released) == 7 else released
            )
        except ValueError as error:
            raise ValueError(f"Invalid release date in {index}") from error
        if released not in {day.isoformat(), day.isoformat()[:7]}:
            raise ValueError(f"Expected YYYY-MM-DD or YYYY-MM in {index}")
        pages = []
        if data.get("source"):
            pages.append(SetPage.from_content(path, data, body))
        elif not data.get("archive") or body.strip():
            raise ValueError(f"Missing set source in {index}")
        for file in sorted(directory.rglob("*.md")):
            if file == index:
                continue
            name = file.relative_to(directory).with_suffix("").as_posix()
            child = route(f"{path}/{name.removesuffix('/index')}")
            pages.append(SetPage.from_content(child, *read_page(file)))
        if article := data.get("archive"):
            target = f"{path}/archive" if data.get("source") else path
            pages.append(
                SetPage.from_article(
                    target,
                    article,
                    content,
                    data.get("aliases", []) if target == path else [],
                )
            )
        pages.sort(
            key=lambda item: (
                item.path != path,
                item.path != f"{path}/minisite",
                item.path.endswith("/archive"),
                item.path,
            )
        )
        for key in ("art", "thumb"):
            if data.get(key):
                _check_url(data[key])
        for link in data.get("related", []):
            destination, marker, fragment = link["path"].partition("#")
            route(destination)
            if marker:
                component(fragment)
        return cls(
            path,
            data["title"],
            released,
            data.get("code", ""),
            data["category"],
            data.get("art", ""),
            data.get("thumb", data.get("art", "")),
            data.get("art_type", "banner"),
            data.get("related", []),
            pages,
        )

    @property
    def year(self) -> int:
        """Group a release by the year it went on sale."""
        return int(self.released[:4])

    @property
    def index_anchor(self) -> str:
        """Return to the release itself in the set directory."""
        return f"set-{self.path.rsplit('/', 1)[-1]}"

    @property
    def has_minisite(self) -> bool:
        """Return whether the release includes a separate minisite."""
        return any(page.path == f"{self.path}/minisite" for page in self.pages)

    @property
    def versions(self) -> list[SetPage]:
        """Keep interior minisite links out of the list of editions."""
        return [
            page
            for page in self.pages
            if "/" not in page.path.removeprefix(self.path).lstrip("/")
        ]


@dataclass(frozen=True, slots=True)
class SetCollection:
    """The release directory and its reviewed Wizards URL aliases."""

    releases: list[Release]
    urls: dict[str, str]

    @classmethod
    def read(cls, root: Path) -> SetCollection:
        """Leave undated links alone when Wizards reused an address across years."""
        releases = [
            Release.read(index.parent, root / "content")
            for index in sorted((root / "sets").glob("*/index.md"))
        ]
        releases.sort(key=lambda item: (item.released, item.title.casefold()))
        urls: dict[str, str] = {}
        ambiguous = set()
        for item in releases:
            for page in item.pages:
                for url, fragment in page.aliases:
                    target = page.path
                    if fragment:
                        if f'id="{component(fragment)}"' not in page.markdown:
                            raise ValueError(
                                f"Missing section for {url} on {page.path}"
                            )
                        target += f"#{fragment}"
                    if urls.setdefault(url, target) != target:
                        ambiguous.add(url)
        for url in ambiguous:
            del urls[url]
        return cls(releases, urls)

    def write(self, site: Site, links: MediaLinks, cards: CardLinks) -> None:
        """Write one directory entry per release and a route per preserved page."""
        # Browse forward in time with the arrows. Keep the directory newest
        # first and break same-day ties alphabetically in both views.
        newest = sorted(self.releases, key=lambda item: item.released, reverse=True)
        years = [
            (year, list(items))
            for year, items in groupby(newest, key=lambda item: item.year)
        ]
        site.page(
            SETS_ROUTE,
            render_page(
                "sets.html",
                "Sets",
                SETS_ROUTE,
                years=years,
                script="/assets/sets.js" if years else "",
            ),
        )
        # When sets share an article, the first page we write represents it in search.
        positions = {item.path: i for i, item in enumerate(self.releases)}
        for item in newest:
            index = positions[item.path]
            previous = self.releases[index - 1] if index else None
            following = (
                self.releases[index + 1] if index + 1 < len(self.releases) else None
            )
            for page in item.pages:
                for root, (title, template) in SET_MINISITES.items():
                    if page.path == root or page.path.startswith(f"{root}/"):
                        break
                else:
                    template, root, title = "set.html", item.path, item.title
                if page.path != root:
                    title += f" · {page.label}"
                site.content_page(
                    template,
                    title,
                    page.path,
                    page.markdown,
                    links,
                    cards,
                    source_path=page.article,
                    search_article=page.search_article,
                    product=item,
                    root_path=root,
                    previous=previous,
                    following=following,
                    current=page,
                    area_urls={
                        area["href"]: links.resolve(
                            area["href"], cards, page=page.path
                        )[0]
                        or area["href"]
                        for area in (page.layout or {}).get("areas", [])
                    },
                )
