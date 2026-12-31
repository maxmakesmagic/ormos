"""Verify archived Flash placement and article backlinks."""

from html import unescape
from pathlib import Path

import pytest

from ormos.card_links import CardLinks
from ormos.content import render_document
from ormos.flash import RUFFLE_RUNTIME_FILES, FlashItem, FlashLibrary
from ormos.html import render_template
from ormos.media_links import MediaLinks
from ormos.paths import site_file, write_new
from ormos.sets import SetCollection
from ormos.site import Site


def test_movie_inside_download() -> None:
    """Keep links to downloads distinct from the extracted movie."""
    archives = (
        "https://wizards.com/saver.zip",
        "https://wizards.com/saver.sit",
        "https://wizards.com/saver.EXE",
    )
    row = {
        "sha256": "f" * 64,
        "title": "Screensaver",
        "filename": "saver.swf",
        "archive_urls": list(archives),
    }
    movie = FlashItem.read(row)
    references = FlashLibrary((movie,)).references()
    assert movie.source_urls == archives
    assert movie.filename == "saver.swf"
    assert references.matches("", archives) == ()
    assert references.matches("", (), marker_ids=(movie.id,)) == (movie,)

    with pytest.raises(ValueError, match="Invalid Flash catalog entry"):
        FlashItem.read(
            {
                "sha256": movie.digest,
                "title": movie.title,
                "original_urls": [archives[-1]],
            }
        )
    with pytest.raises(ValueError, match="Invalid Flash filename"):
        FlashItem.read({**row, "filename": "saver.zip"})
    with pytest.raises(ValueError, match="Invalid Flash catalog entry"):
        FlashItem.read({**row, "original_urls": ["https://wizards.com/saver.swf"]})


def test_jigsaw_offers_puzzle_image_without_wallpaper(tmp_path: Path) -> None:
    """Fetch the movie and image from their public archive URLs."""
    image_digest = "b" * 64
    puzzle = FlashItem.read(
        {
            "sha256": "a" * 64,
            "title": "Archive puzzle",
            "original_urls": [
                "http://wizards.com/mtg_puzzle.swf?stgImage=images/mtg_puzzle1.jpg"
            ],
            "image_sha256": image_digest,
        }
    )
    site = Site(tmp_path / "site")
    assets = site.output / "assets"
    assets.mkdir(parents=True)
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    for filename in RUFFLE_RUNTIME_FILES:
        (runtime / filename).touch()
    library = FlashLibrary((puzzle,))
    library.write_assets(assets, runtime)
    library.write_pages(site)
    page = site_file(site.output, puzzle.path).read_text(encoding="utf-8")
    index = site_file(site.output, "/flash").read_text(encoding="utf-8")
    image = f"https://i.ormos.uk/bb/bb/{image_digest}.jpg?cors=1"
    movie = f"https://media.ormos.uk/aa/aa/{puzzle.digest}.swf?cors=1"
    flash_connect = "connect-src 'self' https://media.ormos.uk https://i.ormos.uk"

    assert not any(assets.rglob("*.swf"))
    assert not any(assets.rglob("*.jpg"))
    assert f'data-flash-player="{movie}"' in page
    assert f'data-flash-image="{image}"' in page
    assert '"stgImage": "images/mtg_puzzle1.jpg"' in unescape(page)
    assert f'<a href="{movie}">Open SWF file</a>' in page
    assert f'<a href="{image}">Open puzzle image</a>' in page
    assert "Open wallpaper" not in page
    assert flash_connect in page
    assert flash_connect not in index


def test_embedded_movie_uses_poster_as_player_control() -> None:
    """Use the archived artwork to open the embedded player."""
    poster = "https://i.ormos.uk/eye.jpg"
    movie = FlashItem.read(
        {
            "sha256": "a" * 64,
            "title": "The Secrets of the Eye",
            "original_urls": ["http://wizards.com/eye.swf"],
            "poster_url": poster,
        }
    )
    embed = render_template("flash-player.html", item=movie, embedded=True)
    standalone = render_template("flash-player.html", item=movie, embedded=False)

    assert "<details data-flash-preview" in embed
    assert f'src="{poster}"' in embed
    assert "data-flash-preview" not in standalone


def test_flash_marker_embeds_in_place_and_links_back(tmp_path: Path) -> None:
    """Embed the eye animation once between the surrounding paragraphs."""
    eye = FlashItem.read(
        {
            "sha256": "b9039d6a10b41cd7ba52e99f076dac6e969213562da6896d36fa64b176fbf7c2",
            "title": "stf84 eye",
            "original_urls": ["http://wizards.com/mtg/images/daily/stf/stf84_eye.swf"],
        }
    )
    source = (
        tmp_path / "en/articles/savortheflavor/2010/03-31-the-battle-of-fort-keff.md"
    )
    source.parent.mkdir(parents=True)
    source.write_text(
        f"""---
id: gz3z68ec
kind: article
title: The Battle of Fort Keff
---
A world that lured planeswalkers, then killed them in any number of gruesome ways.

![Eye of Ugin animation]({eye.path})

Chandra wasn't a woman who would appreciate his protectiveness.
""",
        encoding="utf-8",
    )
    library = FlashLibrary((eye,))
    site = Site(tmp_path / "site")
    document, _ = render_document(
        source, tmp_path, site.output, flash=library.references()
    )
    site.add_document(document)
    library.write_pages(site)

    article = site_file(site.output, document.path).read_text(encoding="utf-8")
    player = f'data-flash-player="{eye.movie_url}"'
    assert document.id == "gz3z68ec"
    assert document.flash_ids == (eye.id,)
    assert article.count(player) == 1
    assert article.count("/assets/ruffle/ruffle.js") == 1
    assert "connect-src 'self' https://media.ormos.uk" in article
    assert "connect-src 'self' https://media.ormos.uk https://i.ormos.uk" not in article
    assert (
        article.index("killed them in any number of gruesome ways.")
        < article.index(player)
        < article.index("Chandra wasn't a woman who would appreciate")
    )
    assert f'href="{eye.path}"' in article
    assert 'aria-label="Eye of Ugin animation Flash player"' in article
    assert f'src="{eye.path}"' not in article

    detail = site_file(site.output, eye.path).read_text(encoding="utf-8")
    assert f'<a href="{document.path}">The Battle of Fort Keff</a>' in detail


def test_flash_uses_source_links_for_unplaced_movies(tmp_path: Path) -> None:
    """Use durable references and leave extraction warnings as metadata."""
    recovered = FlashItem.read(
        {
            "sha256": "a" * 64,
            "title": "Recovered movie",
            "original_urls": ["http://wizards.com/mtg/images/recovered.swf"],
        }
    )
    linked = FlashItem.read(
        {
            "sha256": "b" * 64,
            "title": "Linked movie",
            "original_urls": ["http://wizards.com/linked.swf?style=1&size=2"],
        }
    )
    unrelated = FlashItem.read(
        {
            "sha256": "c" * 64,
            "title": "Unrelated movie",
            "original_urls": ["http://wizards.com/other.swf"],
        }
    )
    flash = FlashLibrary((recovered, linked, unrelated)).references()
    source = tmp_path / "en/articles/example.md"
    source.parent.mkdir(parents=True)
    source.write_text(
        """---
id: example
kind: article
title: Article with Flash
archive_source:
  url: https://magic.wizards.com/en/articles/example
render_recovery:
- code: unsupported_embedded_media
  target: /mtg/images/recovered.swf
- code: unsupported_embedded_media
  target: https://example.org/other.swf
---
The **original body** is still here.

[Watch the movie](https://www.wizards.com/linked.swf?size=2&style=1)

[Unrelated location](https://example.org/other.swf)

[Open a catalog entry](/flash/cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc)

![Regular image](/assets/example.png)

![Unknown animation](/flash/eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee)
""",
        encoding="utf-8",
    )
    output = tmp_path / "output"
    document, _ = render_document(source, tmp_path, output, flash=flash)
    article = site_file(output, document.path).read_text(encoding="utf-8")

    assert document.flash_ids == (linked.id, unrelated.id)
    site = Site(output)
    site.add_document(document)
    FlashLibrary((recovered, linked, unrelated)).write_pages(site)
    for item in (linked, unrelated):
        player = site_file(output, item.path).read_text(encoding="utf-8")
        assert f'href="{document.path}">Article with Flash</a>' in player
    assert document.path not in site_file(output, recovered.path).read_text()
    assert article.count("data-flash-embedded") == 1
    assert "The <strong>original body</strong> is still here." in article
    assert "Watch the movie</a>" in article
    assert "Unrelated location</a>" in article
    assert f'href="{unrelated.path}">Open a catalog entry</a>' in article
    assert 'src="/assets/example.png" alt="Regular image"' in article
    assert "<p>Unknown animation</p>" in article
    assert "Archived Flash" not in article
    assert article.index(f'data-flash-player="{linked.movie_url}"') > article.index(
        "Unrelated location</a>"
    )
    assert recovered.movie_url not in article
    assert unrelated.movie_url not in article


def test_flash_links_back_to_sets_and_minisites(tmp_path: Path) -> None:
    """Link to every referring page, even when a menu repeats a text link."""
    puzzle = FlashItem.read(
        {
            "id": "b" * 64,
            "sha256": "a" * 64,
            "title": "Puzzle",
            "original_urls": ["http://www.wizards.com/puzzle.swf"],
        }
    )
    source = tmp_path / "source"
    site = Site(tmp_path / "site", flash=FlashLibrary((puzzle,)).references())
    write_new(
        source / "sites" / "standalone.md",
        f"# Standalone & friends\n\n[Play](https://archive.ormos.uk{puzzle.path}#play)\n",
    )
    release = source / "sets" / "future-sight"
    write_new(
        release / "index.md",
        f"""---
title: Future Sight
category: Expansion
released: '2007-05-04'
source:
  url: http://www.wizards.com/future-sight
  captured_at: '2007-04-01'
---
[Play]({puzzle.path}?play=1)
""",
    )
    write_new(
        release / "minisite" / "index.md",
        f"""---
label: Launch minisite
source:
  url: http://www.wizards.com/future-sight/home
  captured_at: '2007-04-01'
---
[Other site](https://example.com{puzzle.path})
""",
    )
    write_new(
        release / "minisite" / "glimmers.md",
        f"""---
label: Glimmers of Hope
source:
  url: http://www.wizards.com/future-sight/glimmers
  captured_at: '2007-04-01'
layout:
  width: 100
  height: 100
  images: []
  areas:
  - {{href: {puzzle.path}, label: Play, left: 0, top: 0, width: 100, height: 100}}
---
![Play again]({puzzle.path})
""",
    )
    links = MediaLinks(frozenset(), {})
    cards = CardLinks.read(source / "data")
    site.standalone_pages(source / "sites", links, cards)
    SetCollection.read(source).write(site, links, cards)
    FlashLibrary((puzzle,)).write_pages(site)
    player = site_file(site.output, puzzle.path).read_text(encoding="utf-8")
    assert '<a href="/standalone">Standalone &amp; friends</a>' in player
    assert '<a href="/sets/future-sight">Future Sight</a>' in player
    assert 'href="/sets/future-sight/minisite"' not in player
    child = "/sets/future-sight/minisite/glimmers"
    page = site_file(site.output, child).read_text(encoding="utf-8")
    assert page.count(f'data-flash-player="{puzzle.movie_url}"') == 1
    assert "/assets/ruffle/ruffle.js" in page
    assert "/assets/flash-player.js" in page
    assert (
        "/assets/ruffle/"
        not in site_file(site.output, "/sets/future-sight").read_text()
    )
    assert player.count(f'href="{child}"') == 1
    assert f'href="{child}">Future Sight · Glimmers of Hope</a>' in player
