"""Check that missing historic downloads reach the archive fallback."""

from __future__ import annotations

import json
import re
from dataclasses import replace
from html import escape, unescape
from typing import TYPE_CHECKING
from urllib.parse import parse_qs, urlencode, urlsplit

import pytest

from ormos.build import ArchiveBuilder
from ormos.card_links import CardLink, CardLinks
from ormos.content import render_body
from ormos.media_links import MediaLinks
from ormos.paths import site_file, write_new

if TYPE_CHECKING:
    from pathlib import Path

_MISSING = "http://webcast2.wizards.com/podcasts/11philadelphia/ptphi_1.mp3?a=1&b=2"
_RECOVERED = "http://www.wizards.com/sideboard/match.zip"
_TARGET = f"https://media.ormos.uk/ab/cd/abcd{'1' * 60}.mp4"
_ARTICLE = "/en/articles/podcast/2011/09-02-podcasting-from-magic-weekend-philadelphia"
_WAYBACK = "https://web.archive.org/web/20040223000000id_/"
_LIVE = "http://media.wizards.com/2021/downloads/rules.pdf"
_LIVE_ALIAS = "http://www.wizards.com/dci/downloads/old-rules.pdf"
_LIVE_TARGET = _LIVE.replace("http:", "https:")


def test_archive_build_routes_known_missing_links(tmp_path: Path) -> None:
    """Mark curated missing links and prefer recovered copies in the normal build."""
    data = tmp_path / "data"
    replay = _WAYBACK + _MISSING.replace("?", "%20?") + "#t=6"
    registry = data / "missing-media.jsonl"
    write_new(
        registry,
        "".join(json.dumps({"url": url}) + "\n" for url in (_MISSING, _RECOVERED)),
    )
    write_new(
        data / "media-urls.jsonl",
        "".join(
            json.dumps(
                {"kind": "media", "original_url": original, "target_url": target}
            )
            + "\n"
            for original, target in (
                (_RECOVERED.replace("http://www.", "https://"), _TARGET),
                (_LIVE, _LIVE_TARGET),
                (_LIVE_ALIAS, _WAYBACK + _LIVE),
            )
        ),
    )
    write_new(
        tmp_path / "source" / "content" / "philadelphia.md",
        f"---\nid: philadelphia\npath: {_ARTICLE}\nkind: article\ntitle: Philadelphia podcast\n---\n"
        f"\n[**Modern Metagame Madness**]({_MISSING}#t=12)\n\n"
        f'<a title="Archived &quot;match&quot;" href="{_RECOVERED}#t=4">Recovered clip</a>\n\n'
        f"[Missing replay]({replay})\n\n"
        f"[Recovered replay]({_WAYBACK}{_RECOVERED}%20#t=8)\n\n"
        f"[Unreviewed link]({_MISSING.replace('a=1', 'a=3')})\n\n"
        f"[Unreviewed replay]({_WAYBACK}{_MISSING.replace('a=1', 'a=3')})\n\n"
        f"[Rules]({_LIVE})\n\n"
        f"[Old rules]({_WAYBACK}{_LIVE_ALIAS}%20#page=3)\n\n"
        f"![Original image]({_MISSING})\n",
    )
    output = tmp_path / "site"
    with pytest.raises(ValueError) as error:
        ArchiveBuilder(
            tmp_path / "source", data, output, 1, require_direct_downloads=True
        ).build()
    assert str(error.value) == (
        f"{_ARTICLE}: replace {_RECOVERED}#t=4 with {_TARGET}#t=4 in Markdown"
    )
    assert not output.exists()
    ArchiveBuilder(tmp_path / "source", data, output, 1).build()

    article = site_file(output, _ARTICLE).read_text()
    assert article.count('class="missing-media-warning"') == 2
    assert "<strong>Modern Metagame Madness</strong>" in article
    assert '<span class="visually-hidden"> (Media not found)</span></a>' in article
    fallbacks = re.findall(r'href="(/media-not-found\?[^"]*)"', article)
    assert [parse_qs(urlsplit(unescape(url)).query) for url in fallbacks] == [
        {"url": [f"{_MISSING}#t=12"]},
        {"url": [replay]},
    ]
    assert f'href="{_TARGET}#t=4">Recovered clip</a>' in article
    assert f'href="{_TARGET}#t=8">Recovered replay</a>' in article
    assert 'title="Archived &quot;match&quot;"' in article
    assert 'ptphi_1.mp3?a=3&amp;b=2">Unreviewed link</a>' in article
    assert 'ptphi_1.mp3?a=3&amp;b=2">Unreviewed replay</a>' in article
    assert f'href="{_LIVE_TARGET}">Rules</a>' in article
    assert f'href="{_WAYBACK}{_LIVE}#page=3">Old rules</a>' in article
    assert 'ptphi_1.mp3?a=1&amp;b=2" alt="Original image"' in article
    page = site_file(output, "/media-not-found").read_text()
    assert "<h1>Media not found</h1>" in page
    assert "Fblthp took a wrong turn." in page
    assert 'src="/assets/media-not-found.js"' in page
    assert (output / "assets" / "media-not-found.js").is_file()


def test_require_direct_downloads_keeps_video_pages_and_citations() -> None:
    """Only a file lookup needs an edit, even if the final link opens a video page."""
    url = f"{_WAYBACK}{_RECOVERED}%20"
    video = "/videos/final"
    gatherer = "https://gatherer.wizards.com/default.asp?output=textchecklist"
    links = MediaLinks(
        frozenset({_MISSING}),
        {
            ("wizards.com", "/sideboard/match.zip", ""): _TARGET,
            ("wizards.com", "/ambiguous.zip", ""): None,
            ("wizards.com", "/rules.pdf", ""): _LIVE_TARGET,
        },
        gatherer={gatherer: _TARGET},
        video_pages={"final": {_TARGET: video}},
        require_direct_downloads=True,
    )
    with pytest.raises(ValueError) as error:
        links.rewrite(render_body(f"[Watch]({url})"), page=_ARTICLE, article_id="final")
    assert str(error.value) == f"{_ARTICLE}: replace {url} with {_TARGET} in Markdown"
    body = render_body(
        f"[Watch]({_TARGET}) [Download]({_TARGET}) [Skip]({_TARGET}#t=8) "
        f"[Source]({url}) [Card list]({gatherer}) "
        "[Other](http://wizards.com/ambiguous.zip) [Rules](http://wizards.com/rules.pdf)"
    )
    html = links.rewrite(body, page=_ARTICLE, article_id="final", citations=(url,))
    assert f'href="{video}">Watch' in html
    assert f'href="{_TARGET}">Download' in html
    assert f'href="{_TARGET}#t=8">Skip' in html
    assert f'href="{url}">Source' in html
    assert f'href="{_LIVE_TARGET}">Rules' in html
    assert 'href="http://wizards.com/ambiguous.zip"' in html


def test_empty_deck_downloads(tmp_path: Path) -> None:
    """Show one link per missing button and keep the surviving text and images."""
    source = "https://www.wizards.com/magic/decks/houseofcards/cm79_Ouphe.dec"
    replay = _WAYBACK + source.replace("https://www.", "http://")
    target = _TARGET.replace(".mp4", ".dec")
    write_new(
        tmp_path / "media-urls.jsonl",
        json.dumps({"original_url": source, "target_url": target, "kind": "media"}),
    )
    links = MediaLinks.read(tmp_path)
    button = '<img src="https://i.ormos.uk/button.gif" alt="Download">'
    lost = '<p><a href="http://wizards.com/magic/decks/lost.dec"></a></p>'
    body = (
        render_body(f"[]({replay})\n\n" * 3)
        + f'<p><a href="{source}">Original label</a></p>\n'
        + f'<p><a href="{source}">{button}</a></p>\n'
        + render_body(f"**[]({source})**")
        + lost
    )
    download = f'<a href="{target}">Download Magic Online Deck File</a>'
    assert links.rewrite(body) == (
        f"<p>{download}</p>\n"
        f'<p><a href="{target}">Original label</a></p>\n'
        f'<p><a href="{target}">{button}</a></p>\n'
        f"<p><strong>{download}</strong></p>\n" + lost
    )


def test_rewriting_only_touches_real_media_and_card_anchors() -> None:
    """Keep quoted markup intact and edit the expected links in sanitized HTML."""
    card_source = (
        "https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Black+Lotus"
    )
    card = CardLink(
        "Black Lotus",
        "https://scryfall.com/card/lea/232/black-lotus",
        "https://cards.scryfall.io/normal/front/b/l/lotus.jpg",
    )
    cards = CardLinks({"black lotus": card}, {}, {})
    links = MediaLinks(
        frozenset({_MISSING}), {("wizards.com", "/sideboard/match.zip", ""): _TARGET}
    )
    quoted = f'<abbr title="See > <a href={escape(_MISSING)}>fake</a>">Example</abbr>'
    missing_label = '<abbr title="Fake </a> then >">Missing</abbr>'
    unchanged = '<a href="/unchanged">Unchanged</a>'
    body = render_body(
        f"{quoted}\n\n"
        f'<a title="archived &gt; old" href="{_RECOVERED}">Recovered</a> '
        f'<a href="{_MISSING}">{missing_label}</a> '
        f'<a href="{card_source}">Lotus</a> {unchanged}\n'
    )
    expected = (
        f'<p><abbr title="See &gt; &lt;a href={escape(_MISSING)}'
        '&gt;fake&lt;/a&gt;">Example</abbr></p>\n<p>'
        f'<a title="archived &gt; old" href="{_TARGET}">Recovered</a> '
        f'<a href="/media-not-found?{urlencode({"url": _MISSING})}">'
        '<abbr title="Fake &lt;/a&gt; then &gt;">Missing</abbr>'
        '<span class="missing-media-warning" aria-hidden="true">⚠</span>'
        '<span class="visually-hidden"> (Media not found)</span></a> '
        f'<a href="{card.href}" data-card-name="{card.name}" data-card-image="{card.image}">'
        f"Lotus</a> {unchanged}</p>\n"
    )

    assert links.rewrite(body, cards=cards) == expected


@pytest.mark.parametrize(
    ("copies", "target"),
    [
        ([], _LIVE_TARGET),
        ([_TARGET], _TARGET),
        ([_TARGET, _TARGET.replace(".mp4", ".zip")], None),
    ],
)
def test_media_priority_without_a_missing_registry(
    tmp_path: Path, copies: list[str], target: str | None
) -> None:
    """Prefer a single Ormos copy and preserve ambiguity between Ormos copies."""
    hosted_alias = _LIVE_ALIAS.replace("http://www.", "https://")
    mappings = [(_LIVE_ALIAS, _LIVE_TARGET)]
    mappings.extend((hosted_alias, copy) for copy in copies)
    write_new(
        tmp_path / "media-urls.jsonl",
        "".join(
            json.dumps({"kind": "media", "original_url": original, "target_url": url})
            + "\n"
            for original, url in mappings
        ),
    )
    assert MediaLinks.read(tmp_path).destination(_LIVE_ALIAS) == (target, False)


def test_podcast_source_lookup_precedes_missing_warning(tmp_path: Path) -> None:
    """Use the original recovered MP3 when the podcast catalog supplies the alias."""
    audio = _TARGET.removesuffix(".mp4") + ".mp3"
    write_new(tmp_path / "missing-media.jsonl", json.dumps({"url": _MISSING}) + "\n")
    write_new(
        tmp_path / "podcasts.json",
        json.dumps(
            {
                "podcasts": [
                    {
                        "url": audio,
                        "original_urls": [_MISSING.replace("http:", "https:")],
                    }
                ]
            }
        ),
    )
    assert MediaLinks.read(tmp_path).destination(_MISSING) == (audio, False)


def test_registry_rejects_urls_outside_wizards(tmp_path: Path) -> None:
    """Only recorded Wizards media addresses qualify for a missing-media warning."""
    write_new(
        tmp_path / "missing-media.jsonl",
        json.dumps({"url": _MISSING.replace(".wizards.com", ".wizards.com.invalid")})
        + "\n",
    )
    with pytest.raises(ValueError, match="Invalid missing media address"):
        MediaLinks.read(tmp_path)


def test_wallpaper_links_only_use_reviewed_downloads(tmp_path: Path) -> None:
    """Use full-size images for links and leave inline previews alone."""
    source = "http://www.wizards.com/magic/wallpaper.jpg"
    target = "https://i.ormos.uk/ab/cd/wallpaper.jpg"
    rows = [
        (source, target, True),
        (source + "?small", target, False),
        (source + "?other", "https://i.ormos.uk.invalid/wallpaper.jpg", True),
        (source + "?space", target + " extra", True),
    ]
    write_new(
        tmp_path / "media-urls.jsonl",
        "".join(
            json.dumps(
                {
                    "kind": "image",
                    "original_url": url,
                    "target_url": image,
                    "download": download,
                }
            )
            + "\n"
            for url, image, download in rows
        ),
    )
    links = MediaLinks.read(tmp_path)
    preview = f'<img src="{source}" alt="Wallpaper">'
    strict = replace(links, require_direct_downloads=True)
    assert strict.rewrite(preview) == preview
    with pytest.raises(ValueError, match=re.escape(target)):
        strict.rewrite(f'<a href="{_WAYBACK}{source}">{preview}</a>', page="/sets/test")
    for url in (source, _WAYBACK + source):
        assert links.rewrite(f'<a href="{url}">{preview}</a>') == (
            f'<a href="{target}">{preview}</a>'
        )
    for url, _, _ in rows[1:]:
        assert links.destination(url) == (None, False)


def test_gatherer_links_preserve_the_original_labels(tmp_path: Path) -> None:
    """Keep the image printing separate from the one linked by the caption."""
    base = "http://gatherer.wizards.com"
    image = f"{base}/Handlers/Image.ashx?type=card&multiverseid=185815"
    details = f"{base}/Pages/Card/Details.aspx?multiverseid=393821"
    search = f"{base}/Pages/Search/Default.aspx?set=%5B%22Duel%20Decks%22%5D"
    picture = "https://i.ormos.uk/1a/bc/earlier-printing.jpg"
    card = "https://gatherer.wizards.com/DD3_JVC/en-us/34/chandra-nalaar"
    gallery = "https://gatherer.wizards.com/sets/DDF"
    page = "/sets/example"
    write_new(
        tmp_path / "media-urls.jsonl",
        json.dumps(
            {
                "kind": "image",
                "original_url": image,
                "target_url": picture,
                "inline_on": [page],
            }
        ),
    )
    write_new(
        tmp_path / "gatherer-links.jsonl",
        "".join(
            json.dumps({"original_url": source, "target_url": dest}) + "\n"
            for source, dest in ((details, card), (search, gallery))
        ),
    )
    links = MediaLinks.read(tmp_path)
    body = render_body(
        f"[![Chandra]({image})]({_WAYBACK}{details})\n\n"
        f"[SEE CARD IN THE GATHERER]({_WAYBACK}{details})\n\n"
        f"[See **all** cards in Gatherer]({search})"
    )
    expected = (
        body.replace(escape(image), picture)
        .replace(_WAYBACK + details, card)
        .replace(search, gallery)
    )
    assert "SEE CARD IN THE GATHERER" in expected
    assert all(url in expected for url in (picture, card, gallery))
    assert links.rewrite(body, cards=CardLinks.read(tmp_path), page=page) == expected
    assert links.rewrite(body, page="/sets/other") == expected.replace(
        picture, escape(image)
    )
    assert links.resolve(details, None) == (card, False, None)
    other = render_body(
        f"[Another printing]({details}0) [Another query]({search}&color=red) "
        f"![Another image]({image}1) ![Not an image]({details})"
    )
    assert links.rewrite(other, cards=CardLinks.read(tmp_path), page=page) == other


@pytest.mark.parametrize(
    ("source", "target"),
    [
        (
            "https://gatherer.wizards.com.example/card",
            "https://gatherer.wizards.com/sets/DDF",
        ),
        (
            "https://gatherer.wizards.com/card",
            "https://scryfall.com.example/card/jvc/34",
        ),
        ("https://gatherer.wizards.com/card", "/sets/../something"),
        ("https://gatherer.wizards.com/card", "https://gatherer.wizards.com.example/"),
    ],
)
def test_reject_invalid_gatherer_links(
    tmp_path: Path, source: str, target: str
) -> None:
    """Require a Gatherer source and a destination suited to the link."""
    write_new(
        tmp_path / "gatherer-links.jsonl",
        json.dumps({"original_url": source, "target_url": target}),
    )
    with pytest.raises(ValueError):
        MediaLinks.read(tmp_path)
