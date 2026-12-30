"""Exercise the Planeswalkers directory, article links, search and URL lookup."""

import json
from hashlib import sha1
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.check_paths import check_paths
from ormos.content import ArticleSource
from ormos.paths import site_file, write_new
from ormos.search import SearchIndex
from ormos.story import story_urls

DIRECTORY = "/story/planeswalkers"
PROFILE = f"{DIRECTORY}/garruk-wildspeaker"
ORIGINAL = f"http://magic.wizards.com{PROFILE}"
REPLAY = f"https://web.archive.org/web/20160618045607/{ORIGINAL}"
NODE = "http://magic.wizards.com/en/node/116585"
ALIAS = "http://magic.wizards.com/en/content/planeswalker/garruk-wildspeaker"


def test_story_pages(tmp_path: Path) -> None:
    """Resolve only known names and retain source links, IDs and title search."""
    root = tmp_path / "source"
    data = root / "data"
    output = tmp_path / "web"
    data.mkdir(parents=True)
    content = root / "content"
    old = "/en/articles/uncategorised/undated/garruk-wildspeaker-2"
    write_new(
        data / "redirects.jsonl",
        json.dumps({"path": old, "target": PROFILE, "kind": "path-history"}) + "\n",
    )
    write_new(
        content / "story/planeswalkers.md",
        f"---\nid: index\nkind: story\npath: {DIRECTORY}\ntitle: Planeswalkers\n---\n"
        f"[LEARN MORE]({REPLAY}) [Still missing]({REPLAY}-unknown)\n",
    )
    portrait = "https://i.ormos.uk/portrait.jpg"
    source = content / f"{PROFILE[1:]}.md"
    write_new(
        source,
        f"---\nid: garruk\nkind: story\npath: {PROFILE}\ntitle: Garruk Wildspeaker\n"
        f"image: {portrait}\narchive_source:\n  url: {NODE}\n"
        f"  wayback_url: {REPLAY}\nsource_aliases:\n- {ALIAS}\n---\n## Biography\n",
    )
    write_new(
        root / "sites/example.md",
        f"# Example\n\n[Learn More]({ALIAS}) [Node](https://magic.wizards.com/node/116585)\n",
    )
    assert check_paths(content) == 0
    ArchiveBuilder(root, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text(encoding="utf-8")

    assert page("/minisites").count(f'href="{DIRECTORY}"') == 1
    random_pages = output / "assets/random-articles"
    assert json.loads((random_pages / "i.json").read_text()) == ["index"]
    assert json.loads((random_pages / "g.json").read_text()) == ["garruk"]
    assert json.loads((random_pages / "sites.json").read_text()) == ["/example"]
    assert f'href="{PROFILE}">LEARN MORE</a>' in page(DIRECTORY)
    assert f'href="{REPLAY}-unknown"' in page(DIRECTORY)
    assert page("/example").count(f'href="{PROFILE}"') == 2
    profile = page(PROFILE)
    assert f'href="{DIRECTORY}">All Planeswalkers</a>' in profile
    assert f'src="{portrait}"' in profile
    assert f'href="{REPLAY}"' in profile
    assert f"content{PROFILE}.md" in profile
    assert 'href="/minisites" aria-current="location"' in profile
    redirects = {
        item["path"]: item["target"]
        for item in map(
            json.loads, (output / "redirects.jsonl").read_text().splitlines()
        )
    }
    assert redirects[old] == redirects["/id/garruk"] == PROFILE
    for url in (NODE, ORIGINAL, ALIAS):
        key = sha1(url.encode(), usedforsecurity=False).hexdigest()
        bucket = output / "assets/url-lookup" / f"{key[:2]}.json"
        assert json.loads(bucket.read_bytes())[key[2:]] == "/id/garruk"
    document = ArticleSource.read(source).document
    _, titles = next(SearchIndex._title_shards([document]))
    assert titles[0]["url"] == PROFILE


def test_story_alias_collision(tmp_path: Path) -> None:
    """Do not silently pick one of two profiles for a shared alias."""
    for slug in ("a", "b"):
        write_new(
            tmp_path / f"story/planeswalkers/{slug}.md",
            f"---\nid: {slug}\nkind: story\npath: {DIRECTORY}/{slug}\n"
            f"source_aliases:\n- {NODE}\n---\n",
        )
    with pytest.raises(ValueError, match="Conflicting story URL"):
        story_urls(tmp_path)


def test_story_directories_and_captures(tmp_path: Path) -> None:
    """Resolve historical navigation while preserving citations to source versions."""
    source = tmp_path / "source"
    content = source / "content"
    data = source / "data"
    output = tmp_path / "web"
    data.mkdir(parents=True)
    plane = "https://magic.wizards.com/en/story/alara-plane"
    earlier = "http://magic.wizards.com/en/story/planes/alara"
    capture = f"https://web.archive.org/web/20221201000000id_/{plane}"
    legacy = "http://www.wizards.com/default.asp?x=magic/products/storyline"
    comics = "http://archive.wizards.com/Magic/multiverse/planeswalkers.aspx?x=mtg/multiverse/webcomics/main"
    pages = {
        "planes": ("Planes", f"[Alara]({capture}) [Old link]({earlier})"),
        "planes/alara": ("Alara", f"[Archived capture]({capture})"),
        "multiverse": ("The Magic Multiverse", f"[FAQ]({legacy}FAQ)"),
        "multiverse/faq": ("FAQ", f"[Home]({legacy}) [Unrelated]({legacy}Other)"),
        "webcomics": ("Webcomics", "[Comics](/story/webcomics)"),
    }
    headers = {
        "planes/alara": (
            "archive_source:\n  captured_at: '2016-07-01T12:15:42+00:00'\n"
            f"source_aliases:\n- {plane}\n"
            f"supplemental_sources:\n- wayback_url: {capture}\n"
        ),
        "multiverse": f"archive_source:\n  url: {legacy}\n",
        "multiverse/faq": f"archive_source:\n  url: {legacy}FAQ\n",
        "webcomics": f"source:\n  url: {comics}\n",
    }
    for name, (title, body) in pages.items():
        write_new(
            content / f"story/{name}.md",
            f"---\nid: {name.split('/')[-1]}\nkind: story\npath: /story/{name}\n"
            f"title: {title}\n{headers.get(name, '')}---\n{body}\n",
        )
    assert check_paths(content) == 0
    aliases = story_urls(content)
    assert aliases[comics] == "/story/webcomics"
    assert aliases[earlier.replace(".com/", ".com:80/")] == "/story/planes/alara"
    assert (
        aliases["http://magic.wizards.com/story/alara-plane"] == "/story/planes/alara"
    )
    assert "http://www.wizards.com/default.asp" not in aliases
    ArchiveBuilder(source, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text(encoding="utf-8")

    index = page("/minisites")
    for name in pages:
        path = f"/story/{name}"
        assert index.count(f'href="{path}"') == int("/" not in name)
    assert page("/story/planes").count('href="/story/planes/alara"') == 2
    profile = page("/story/planes/alara")
    assert 'href="/story/planes">All Planes</a>' in profile
    assert 'Captured <time datetime="2016-07-01">1 July 2016</time>' in profile
    assert "article:published_time" not in profile
    assert f'href="{capture}">Archived capture</a>' in profile
    assert 'href="/story/multiverse/faq">FAQ</a>' in page("/story/multiverse")
    faq = page("/story/multiverse/faq")
    assert 'href="/story/multiverse">The Magic Multiverse</a>' in faq
    assert 'href="/story/multiverse">Home</a>' in faq
    assert f'href="{legacy}Other">Unrelated</a>' in faq
    assert "All Planeswalkers" not in page("/story/webcomics")
