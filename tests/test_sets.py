"""Exercise product discovery, original layouts and links from the rest of Ormos."""

import json
from dataclasses import replace
from gzip import decompress
from hashlib import sha1
from html import unescape
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.card_links import CardLinks
from ormos.media_links import MediaLinks
from ormos.paths import site_file, write_new
from ormos.search import PAGEFIND_VERSION
from ormos.sets import Release, SetCollection
from ormos.site import Site

_URL = "http://www.wizards.com/Magic/tcg/products.aspx?x=mtg/tcg/products/theros"
_REPLAY = f"https://web.archive.org/web/20140615230007/{_URL}"


def _search_records(output: Path, *, titles: bool) -> dict[str, dict]:
    bundle = output / "pagefind"
    manifest = (bundle / "titles" if titles else bundle) / "shards.json"
    records = {}
    for shard in json.loads(manifest.read_bytes())["en"]:
        for path in (output / shard.strip("/") / "fragment").glob("*.pf_fragment"):
            record = json.loads(
                decompress(path.read_bytes()).removeprefix(b"pagefind_dcd")
            )
            url = record["url"].removesuffix("/index.html").rstrip("/")
            assert url not in records
            records[url] = record
    return records


def test_product_hubs(tmp_path: Path) -> None:
    """Use real build paths and keep the two kinds of standalone pages separate."""
    root = tmp_path / "source"
    data = root / "data"
    data.mkdir(parents=True)
    output = tmp_path / "web"
    path = "/en/articles/card-set-archive/undated/theros"
    write_new(
        root / f"content{path}.md",
        f"---\nid: archive\npath: {path}\nkind: article\ntitle: Archive\n---\n"
        f"Original description. [Set]({_REPLAY}) [Other]({_URL}/cig) [Visit]({_REPLAY}/launch) [Story]({_REPLAY}#story) [Other section]({_REPLAY}#old) [Page two]({_REPLAY}/page2)\n",
    )
    card = "https://scryfall.com/card/ths/33/wingsteed-rider"
    image = "https://cards.scryfall.io/normal/front/test.jpg"
    write_new(
        data / "scryfall-cards.jsonl",
        json.dumps({"name": "Wingsteed Rider", "href": card, "image": image}) + "\n",
    )
    rider = "[Wingsteed Rider](https://web.archive.org/web/20131001/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wingsteed+Rider)"
    write_new(
        root / "sites/standalone.md",
        f'# Standalone\n\n<h2 id="cards">Cards</h2>\n\n{rider} [Set]({_REPLAY})\n',
    )
    thumb = "https://i.ormos.uk/theros-thumb.webp"
    art = "https://i.ormos.uk/theros.jpg"
    button = "https://i.ormos.uk/button.png"
    hover = "https://i.ormos.uk/over.png"
    write_new(
        root / "sets/theros/index.md",
        f"""---
title: Theros
released: '2013-09-27'
category: Expansion
code: THS
thumb: {thumb}
art: {art}
archive: {path}
related:
- label: Cards
  path: /standalone#cards
aliases:
- {_URL}#story
source:
  url: {_URL}
  wayback_url: {_REPLAY}
  captured_at: '2014-06-15T23:00:07+00:00'
sections:
  chapter-2:
    url: {_URL}/page2
layout:
  width: 900
  height: 700
  images:
  - {{src: "{button}", left: 12, top: 340, width: 100, height: 42}}
  areas:
  - {{label: "Book", href: "{_URL}/book", left: 20, top: 12, width: 60, height: 10}}
  - {{label: "Cards & decks", href: "{path}", hover: "{hover}", left: 12, top: 340, width: 100, height: 42}}
---
<h2 id="story">Story</h2>
<h2 id="chapter-2">Chapter two</h2>

[Cards & decks]({path})

{rider}

<script>bad()</script>
""",
    )
    write_new(
        root / "sets/archive-only/index.md",
        f"---\ntitle: Earlier set\nreleased: '1997-07'\ncategory: Expansion\narchive: {path}\n---\n",
    )
    write_new(
        root / "sets/theros/minisite/index.md",
        f"---\nlabel: Launch minisite\nsource:\n  url: {_URL}/launch\n"
        "  captured_at: '2013-09-01'\n---\nLaunch art\n",
    )
    chapter = "http://ww2.wizards.com/Books/Downloads/sample.zip"
    hosted = f"https://media.ormos.uk/ab/cd/abcd{'1' * 60}.zip"
    write_new(
        data / "media-urls.jsonl",
        json.dumps({"kind": "media", "original_url": chapter, "target_url": hosted})
        + "\n",
    )
    write_new(
        root / "sets/theros/book.md",
        f"---\nlabel: Book\nsource:\n  url: {_URL}/book\n"
        "  captured_at: '2013-09-12'\n---\n"
        f"[Read a sample chapter](https://web.archive.org/web/20130912/{chapter})\n",
    )
    ArchiveBuilder(root, data, output, 1).build()

    def page(url: str) -> str:
        return site_file(output, url).read_text(encoding="utf-8")

    assert '<a href="/sets">Sets</a> <span class="count">2</span>' in page("/")
    assert '<a href="/minisites">Minisites</a> <span class="count">1</span>' in page(
        "/"
    )
    assert "Theros" not in page("/minisites")
    assert json.loads((output / "assets/random-articles/sites.json").read_text()) == [
        "/sets/theros",
        "/sets/theros/minisite",
        "/standalone",
    ]
    index = page("/sets")
    assert index.index("Theros") < index.index("Earlier set")
    assert 'id="set-theros"' in index
    assert f'src="{thumb}"' in index
    for suffix in ("", "/archive", "/book", "/minisite"):
        release = page("/sets/theros" + suffix)
        assert 'href="/sets#set-theros"' in release
        assert 'rel="prev" href="/sets/archive-only"' in release
        assert 'rel="next"' not in release
    assert 'rel="next" href="/sets/theros"' in page("/sets/archive-only")
    assert 'rel="prev"' not in page("/sets/archive-only")
    assert 'data-code="THS"' in index
    assert '<a href="/sets/theros">Set</a>' in page(path)
    assert f'href="{_URL}/cig"' in page(path)
    hub = page("/sets/theros")
    assert '<a href="/standalone#cards">Cards</a>' in hub
    assert '<a href="/sets/theros">Set</a>' in page("/standalone")
    for result in (hub, page("/standalone")):
        assert f'href="{card}"' in result
        assert f'data-card-image="{image}"' in result
        assert 'src="/assets/card-preview.js"' in result
    assert '<span class="set-code">THS</span> Expansion' in index
    assert '<span class="set-code">THS</span> Expansion' in hub
    assert hub.index("/sets/theros/minisite") < hub.index("/sets/theros/book")
    assert f'<a href="{hosted}">Read a sample chapter</a>' in page("/sets/theros/book")
    assert 'href="/sets/theros/book" aria-label="Book"' in hub
    assert 'aria-label="Cards &amp; decks"' in hub
    assert f'<image href="{button}"' in hub
    assert f'<image class="rollover" href="{hover}"' in hub
    assert f'property="og:image" content="{art}"' in hub
    assert f'src="{art}"' in page("/sets/theros/minisite")
    assert 'href="/sets" aria-current="location"' in hub
    assert f'href="{_REPLAY}"' in hub
    assert "<script>bad()" not in hub
    assert 'href="/sets/theros/archive"' in hub
    assert "Original description." in page("/sets/theros/archive")
    assert 'href="/sets/theros/minisite"' in hub
    assert 'data-minisite="1"' in index
    assert '<a href="/sets/theros#story">Story</a>' in page(path)
    assert '<a href="/sets/theros#chapter-2">Page two</a>' in page(path)
    assert f'href="{_REPLAY}#old"' in page(path)
    assert '<h2 id="story">' in hub
    assert "Launch art" in page("/sets/theros/minisite")
    assert '<a href="/sets/theros/minisite">Visit</a>' in page(path)
    assert "Original description." in page("/sets/archive-only")
    assert (output / "assets/sets.css").is_file()
    assert (output / "assets/sets.js").is_file()
    assert not (output / "assets/sets").exists()
    sitemap = (output / "sitemap-001.xml").read_text()
    assert "/sets</loc>" in sitemap
    assert "/sets/theros</loc>" in sitemap
    assert "/sets/theros/minisite</loc>" in sitemap
    assert "/sets/theros/archive</loc>" in sitemap
    assert "/sets/theros/book</loc>" in sitemap
    digest = sha1(_URL.encode(), usedforsecurity=False).hexdigest()
    bucket = output / "assets/url-lookup" / f"{digest[:2]}.json"
    assert json.loads(bucket.read_bytes())[digest[2:]] == "/sets/theros"

    text = _search_records(output, titles=False)
    titles = _search_records(output, titles=True)
    assert (
        set(text)
        == set(titles)
        == {
            "/sets/theros",
            "/sets/theros/book",
            "/sets/theros/minisite",
            "/sets/theros/archive",
            "/standalone",
        }
    )
    for url, record in titles.items():
        assert text[url]["meta"]["title"] == record["content"]
    assert "Launch art" in text["/sets/theros/minisite"]["content"]
    assert titles["/sets/theros/minisite"]["content"] == "Theros · Launch minisite"
    assert "Earlier set" not in text["/sets/theros"]["content"]
    assert "Launch minisite" not in text["/sets/theros/book"]["content"]
    assert "Original description." in text["/sets/theros/archive"]["content"]
    assert "Wingsteed Rider" in text["/standalone"]["content"]


def test_set_search_uses_article_metadata(tmp_path: Path) -> None:
    """Plan the set URL once and respect source filters, dates and exclusions."""
    root = tmp_path / "source"
    data = root / "data"
    output = tmp_path / "web"
    article = "/en/articles/feature/2008/08-14-vanguard"
    hidden = "/en/articles/feature/undated/partial"
    for slug, path, metadata in (
        ("vanguard", article, "published: '2008-08-14'"),
        ("partial", hidden, "search_exclusion: Missing card list."),
    ):
        write_new(
            root / f"content{path}.md",
            f"---\nid: {slug}\nkind: article\npath: {path}\ntitle: {slug}\n"
            "authors:\n- slug: staff\n  name: Staff\n"
            f"column_slug: feature\n{metadata}\n---\nOriginal text\n",
        )
    write_new(
        root / "sets/vanguard/index.md",
        "---\ntitle: Vanguard Series\nreleased: '1997-07'\ncategory: Supplemental\n"
        f"search_article: {article}\nsource:\n  url: {_URL}\n---\nRestored text\n",
    )
    write_new(
        root / "sets/partial/index.md",
        f"---\ntitle: Partial\nreleased: '2002-03-01'\ncategory: Expansion\narchive: {hidden}\n---\n",
    )
    write_new(
        data / "search-plan.json",
        json.dumps(
            {
                "version": 1,
                "pagefind_version": PAGEFIND_VERSION,
                "shards": [
                    {"name": "part-001", "paths": ["/sets/vanguard", "/sets/partial"]}
                ],
            }
        ),
    )
    ArchiveBuilder(root, data, output, 1, pagefind_cache=tmp_path / "cache").build()
    for titles in (False, True):
        results = _search_records(output, titles=titles)
        assert set(results) == {"/sets/vanguard"}
        record = results["/sets/vanguard"]
        assert record["filters"] == {
            "year": ["2008"],
            "column": ["feature"],
            "author": ["staff"],
        }
        assert record["meta"]["title"] == "Vanguard Series"
        assert ("Restored text" in record["content"]) is not titles
    assert site_file(output, article).exists()
    assert site_file(output, "/sets/partial").exists()
    assert site_file(output, hidden).exists()
    order = json.loads((output / "pagefind/order/en.json").read_bytes())
    assert list(order.values()) == [["Vanguard Series", "2008-08-14"]] * 2


def test_reused_product_url(tmp_path: Path) -> None:
    """Choose the right edition for dated links and leave ambiguous links alone."""
    url = "https://magic.wizards.com/en/products/jumpstart"
    for year in (2020, 2022):
        write_new(
            tmp_path / f"sets/jumpstart-{year}/index.md",
            f"""---
title: Jumpstart {year}
released: '{year}-12-01'
category: Supplemental
source:
  url: {url}
  wayback_url: https://web.archive.org/web/{year}1201000000/{url}
  captured_at: '{year}-12-01'
---
Jumpstart
""",
        )
    sets = SetCollection.read(tmp_path)
    links = MediaLinks.read(tmp_path, page_urls=sets.urls)
    assert links.destination(url) == (None, False)
    for year in (2020, 2022):
        replay = f"https://web.archive.org/web/{year}1201000000/{url}"
        assert links.destination(replay) == (f"/sets/jumpstart-{year}", False)


def test_dated_set_source(tmp_path: Path) -> None:
    """Keep a recurring event URL available for other releases."""
    file = tmp_path / "sets/innistrad/index.md"
    url = (
        "http://www.wizards.com/Magic/TCG/Events.aspx?x=mtgcom/events/prerelease-facts"
    )
    replay = f"https://web.archive.org/web/20110923145025/{url}"
    write_new(
        file,
        f"""---
title: Innistrad
released: '2011-09-30'
category: Expansion
source:
  url: {url}
  dated_only: true
  wayback_url: {replay}
---
Prerelease
""",
    )
    links = MediaLinks.read(tmp_path, page_urls=SetCollection.read(tmp_path).urls)
    assert links.destination(replay) == ("/sets/innistrad", False)
    assert links.destination(url) == (None, False)
    other = f"https://web.archive.org/web/20130701000000/{url}"
    assert links.destination(other) == (None, False)

    file.write_text(file.read_text().replace(f"  wayback_url: {replay}", ""))
    with pytest.raises(ValueError, match="Missing dated capture"):
        SetCollection.read(tmp_path)


def test_unsafe_product_link(tmp_path: Path) -> None:
    """Reject executable links in original button metadata."""
    path = tmp_path / "unsafe/index.md"
    write_new(
        path,
        f"""---
title: Unsafe
category: Expansion
released: '2000-01-01'
source:
  url: {_URL}
  captured_at: '2000-01-01'
layout:
  images: []
  areas:
  - href: javascript:alert(1)
---
""",
    )
    with pytest.raises(ValueError, match="Unsafe route|root-relative"):
        Release.read(path.parent, tmp_path)


def test_direct_downloads_in_illustrated_menus(tmp_path: Path) -> None:
    """A menu area can keep a stale link even after its text equivalent changes."""
    original = f"{_URL}/trailer.zip"
    target = "https://media.ormos.uk/ab/cd/trailer.mp4"
    write_new(
        tmp_path / "sets/theros/index.md",
        f"---\ntitle: Theros\ncategory: Expansion\nreleased: '2013-09-27'\n"
        f"source:\n  url: {_URL}\nlayout:\n  images: []\n  areas:\n  - href: {original}\n"
        f"---\n[Trailer]({target})\n",
    )
    write_new(
        tmp_path / "media-urls.jsonl",
        json.dumps({"kind": "media", "original_url": original, "target_url": target}),
    )
    collection = SetCollection.read(tmp_path)
    links = replace(MediaLinks.read(tmp_path), require_direct_downloads=True)
    with pytest.raises(ValueError) as error:
        collection.write(Site(tmp_path / "output"), links, CardLinks.read(tmp_path))
    assert (
        str(error.value)
        == f"/sets/theros: replace {original} with {target} in Markdown"
    )


def test_release_navigation(tmp_path: Path) -> None:
    """Move forward by release date, with alphabetical ties in both views."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    for name, released in (
        ("zeta", "2007-05-04"),
        ("alpha", "2007-10-12"),
        ("beta", "2007-10-12"),
        ("omega", "2007-12"),
    ):
        write_new(
            root / f"sets/{name}/index.md",
            f"---\ntitle: {name.title()}\nreleased: '{released}'\ncategory: Expansion\n"
            f"source:\n  url: {_URL}/{name}\n---\nBody\n",
        )
    collection = SetCollection.read(root)
    collection.write(Site(output), MediaLinks.read(root), CardLinks.read(root))
    index = site_file(output, "/sets").read_text()
    assert (
        index.index("Omega")
        < index.index("Alpha")
        < index.index("Beta")
        < index.index("Zeta")
    )
    alpha = site_file(output, "/sets/alpha").read_text()
    assert 'rel="prev" href="/sets/zeta"' in alpha
    assert 'rel="next" href="/sets/beta"' in alpha
    beta = site_file(output, "/sets/beta").read_text()
    assert 'rel="prev" href="/sets/alpha"' in beta
    assert 'rel="next" href="/sets/omega"' in beta


@pytest.mark.parametrize("released", ["2007", "2007-13", "2007-02-29", "20070401"])
def test_invalid_release_date(tmp_path: Path, released: str) -> None:
    """Require at least a calendar month for release ordering."""
    write_new(tmp_path / "index.md", f"---\nreleased: '{released}'\n---\n")
    with pytest.raises(ValueError, match="release date|YYYY-MM"):
        Release.read(tmp_path, tmp_path)


def test_mirage_oasis(tmp_path: Path) -> None:
    """Find the novel from the directory, the set and both old Wizards addresses."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    data = root / "data"
    data.mkdir(parents=True)
    write_new(
        root / "content/en/articles/feature/1996/mirage.md",
        "---\nid: mir\npath: /en/articles/feature/1996/mirage\n"
        "kind: article\ntitle: Mirage\n---\n[Oasis](http://www.wizards.com/Oasis/Welcome.html)\n",
    )
    base = "/sets/mirage/minisite/oasis"
    url = "http://www.wizards.com/Web_Fun/Oasis"
    write_new(
        root / "sets/mirage/index.md",
        "---\ntitle: Mirage\nreleased: '1996-10-08'\ncategory: Expansion\n"
        f"source:\n  url: {_URL}/mirage\n---\n[Oasis]({url}/Welcome.html)\n",
    )
    start = f"{base}/hakim/tales-in-the-sand"
    write_new(
        root / f"{base[1:]}/index.md",
        f"---\nlabel: Oasis\nsource:\n  url: {url}/Welcome.html\n"
        "aliases:\n- http://www.wizards.com/Oasis/Welcome.html\n---\n"
        f"[Listen]({url}/Hakim/H1.html)\n",
    )
    write_new(
        root / f"{start[1:]}.md",
        f"---\nlabel: Tales in the Sand\nsource:\n  url: {url}/Hakim/H1S.html\n"
        f"aliases:\n- {url}/Hakim/H1.html\n---\nThe first tale.\n",
    )
    ArchiveBuilder(root, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text()

    assert f'href="{base}">Mirage: Oasis</a>' in page("/minisites")
    for path in ("/sets/mirage", "/en/articles/feature/1996/mirage"):
        assert f'href="{base}">Oasis</a>' in page(path)
        assert "oasis.js" not in page(path)
    assert f'href="{start}">Listen</a>' in page(base)
    assert 'href="/assets/oasis.css"' in page(start)
    assert 'href="/sets/mirage/minisite"' in page(start)
    assert f'href="{base}/map"' in page(start)
    assert 'src="/assets/oasis.js"' in page(start)
    assert (output / "assets/oasis.js").is_file()
    text = _search_records(output, titles=False)
    assert text[start]["meta"]["title"] == "Mirage: Oasis · Tales in the Sand"
    assert "The first tale" in text[start]["content"]
    assert "Map and chapters" not in text[start]["content"]


def test_visions_oracle(tmp_path: Path) -> None:
    """Resolve the original frames and link to the reading edition from Visions."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    data = root / "data"
    data.mkdir(parents=True)
    base = "/sets/visions/minisite/oracle"
    url = "http://www.wizards.com/Web_Fun/Oracle"
    article = "/en/articles/feature/1997/visions"
    write_new(
        root / f"content{article}.md",
        f"---\nid: vis\npath: {article}\nkind: article\ntitle: Visions\n---\n"
        f"[Read the story]({url}/Story.html)\n",
    )
    write_new(
        root / "sets/visions/index.md",
        "---\ntitle: Visions\nreleased: '1997-02-03'\ncategory: Expansion\n"
        f"related:\n- label: 'Visions: The Oracle'\n  path: {base}\n"
        f"source:\n  url: {_URL}/visions\n---\nThe expansion.\n",
    )
    write_new(
        root / "sets/visions/minisite/index.md",
        f"---\nlabel: Original website\nsource:\n  url: {_URL}/launch\n---\n"
        f"[The Oracle]({url}/Welcome.html)\n[Hakim]({url}/Sidebar.html)\n",
    )
    write_new(
        root / f"{base[1:]}/index.md",
        f"---\nlabel: The Oracle\nsource:\n  url: {url}/Welcome.html\n"
        f"sections:\n  sidebar:\n    url: {url}/Sidebar.html\n---\n"
        '<div id="sidebar">Hakim, Loreweaver</div>\n\n'
        f"[The fate of the city]({url}/Story.html)\n",
    )
    write_new(
        root / f"{base[1:]}/endings.md",
        f"---\nlabel: Endings\nsource:\n  url: {url}/Story.html\n---\n"
        "<details><summary>The emissaries</summary><p>The battle begins.</p></details>\n",
    )
    ArchiveBuilder(root, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text()

    for path in ("/minisites", "/sets/visions"):
        assert f'href="{base}">Visions: The Oracle</a>' in page(path)
        assert "oracle.css" not in page(path)
    assert f'href="{base}/endings">Read the story</a>' in page(article)
    launch = page("/sets/visions/minisite")
    assert f'href="{base}">The Oracle</a>' in launch
    assert f'href="{base}#sidebar">Hakim</a>' in launch
    assert f'href="{base}/endings">The fate of the city</a>' in page(base)
    endings = page(f"{base}/endings")
    assert 'href="/sets/visions/minisite"' in endings
    assert 'href="/assets/oracle.css"' in endings
    assert 'href="/assets/minisite.css"' in endings
    assert "oasis.js" not in endings
    assert "<details><summary>The emissaries</summary>" in endings
    text = _search_records(output, titles=False)[f"{base}/endings"]
    assert text["meta"]["title"] == "Visions: The Oracle · Endings"
    assert "The battle begins" in text["content"]
    assert "Rules and prizes" not in text["content"]


def test_mirrodin_reports(tmp_path: Path) -> None:
    """Keep the panorama on the homepage and credit each transcription separately."""
    root = tmp_path / "source"
    output = tmp_path / "web"
    data = root / "data"
    data.mkdir(parents=True)
    product = "/sets/scars-of-mirrodin"
    base = f"{product}/minisite"
    art = "https://i.ormos.uk/forest.jpg"
    thread = "http://community.wizards.com/content/forum-topic/2993811"
    replay = f"https://web.archive.org/web/20150922105711/{thread}"
    article = "/en/articles/feature/2011/ria"
    write_new(
        root / f"content{article}.md",
        f"---\nid: ria\npath: {article}\nkind: article\ntitle: Ria\n---\n"
        f"[Forest]({base}#forests,hotspots;G9;0;expanded)\n\n"
        f'[Report]({thread}#post-2)\n\n<h3 id="chapter-2">Chapter Two</h3>\n',
    )
    write_new(
        root / f"{product[1:]}/index.md",
        "---\ntitle: Scars of Mirrodin\nreleased: '2010-10-01'\ncategory: Expansion\n"
        f"source:\n  url: {_URL}/som\n---\nThe set.\n",
    )
    write_new(
        root / f"{base[1:]}/index.md",
        "---\nlabel: Mirrodin\nsource:\n  url: http://www.wizards.com/magic/mirrodin/\n"
        f"layout:\n  images:\n  - name: forests\n    src: {art}\n    width: 4000\n"
        "    artist: Mark Tedin\n    markers:\n    - key: G9\n      x: 49\n      y: 39\n"
        "      entries:\n      - title: 'Ezuri, Renegade Leader'\n"
        f"        page: {base}/ezuri\n        source: {article}\n---\n"
        f'[Read More]({article}#chapter-2)\n\n<h2 id="reports">War reports</h2>\n\n'
        f"[Geth]({base}/geth)\n[Ezuri]({base}/ezuri)\n",
    )
    reports = (("Geth", "DavFlamerock"), ("Ezuri", "AnotherReader"))
    for number, (name, transcriber) in enumerate(reports, 1):
        write_new(
            root / f"{base[1:]}/{name.lower()}.md",
            f"---\nlabel: {name}\nsource:\n  transcriber: {transcriber}\n"
            f"  url: {thread}#post-{number}\n"
            f'  wayback_url: {replay}#post-{number}\n---\n<div id="post-{number}">\n\n'
            f"The report from {name}.\n\n</div>\n",
        )
    ArchiveBuilder(root, data, output, 1).build()

    def page(path: str) -> str:
        return site_file(output, path).read_text()

    assert f'href="{base}">Scars of Mirrodin</a>' in page("/minisites")
    assert f'href="{base}">Mirrodin</a>' in page(product)
    assert f'href="{article}#chapter-2"' in page(base)
    assert 'src="/assets/mirrodin.js"' in page(base)
    assert 'href="/assets/mirrodin.css"' in page(base)
    assert 'value="mirran"' in page(base) and 'value="phyrexian"' in page(base)
    assert f'href="{base}#forests,hotspots;G9;0;expanded"' in page(article)
    assert f'href="{art}" data-land="forests"' in page(base)
    assert 'src="/assets/mirrodin-lands.js"' in page(base)
    data_attr = page(base).split('data-lands="', 1)[1].split('"', 1)[0]
    land = json.loads(unescape(data_attr))[0]
    marker = land["markers"][0]
    assert marker["key"] == "G9"
    assert marker["entries"][0]["page"] == f"{base}/ezuri"
    for name in ("lands.css", "lands.js", "reports.js", "words.json"):
        assert (output / "assets" / f"mirrodin-{name}").is_file()
    assert f'href="{base}/ezuri#post-2"' in page(article)
    for number, (name, transcriber) in enumerate(reports, 1):
        report = page(f"{base}/{name.lower()}")
        assert f'href="{replay}#post-{number}"' in report
        assert (
            f'<span class="transcriber">Transcribed by {transcriber}</span>' in report
        )
    assert f'href="{base}#reports"' in page(f"{base}/ezuri")
    for path in (product, article, f"{base}/geth", f"{base}/ezuri"):
        assert "mirrodin.js" not in page(path)
        assert "mirrodin-lands" not in page(path)
    record = _search_records(output, titles=False)[f"{base}/ezuri"]
    assert record["meta"]["title"] == "Scars of Mirrodin · Ezuri"
    assert "The report from Ezuri." in record["content"]
    assert "DavFlamerock" not in record["content"]
