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
