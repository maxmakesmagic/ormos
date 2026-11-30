"""Check the rendered archive's card links and local preview catalogue."""

import json
from pathlib import Path

from ormos.build import ArchiveBuilder

CITY = "https://scryfall.com/card/arn/60/city-in-a-bottle"
IMAGE = "https://cards.scryfall.io/normal/front/a/b/city.jpg"
DETAILS = "https://gatherer.wizards.com/Pages/Card/Details.aspx"
SEARCH = "https://gatherer.wizards.com/Pages/Search/Default.aspx"
HERO = "https://scryfall.com/card/ths/90/heros-downfall"
REPLAY = "https://web.archive.org/web/20020805000000/"
KNOWN = "City+in+a+Bottle"


def test_archive_build_links_to_card_previews(tmp_path: Path) -> None:
    """Forward named card links, and retain links to specific printings."""
    source = tmp_path / "source"
    content = source / "content"
    content.mkdir(parents=True)
    data = tmp_path / "data"
    data.mkdir()
    (data / "scryfall-cards.jsonl").write_text(
        json.dumps({"name": "City in a Bottle", "href": CITY, "image": IMAGE})
        + "\n"
        + json.dumps({"name": "Hero's Downfall", "href": HERO, "image": IMAGE})
        + "\n",
        encoding="utf-8",
    )
    (content / "review.md").write_text(
        "---\nid: review\nkind: article\npath: /en/articles/review\ntitle: Review\n---\n"
        f"[Original label]({REPLAY}{DETAILS}?name={KNOWN})\n\n"
        "[Old card](http://gatherer.wizards.com/gathererlookup.asp?name=City_in_a_Bottle)\n\n"
        f"[Unknown]({DETAILS}?NaMe=Some+Unlisted+Card)\n\n"
        f"[Bracketed]({REPLAY}{SEARCH}?name=+%5BHero%5D+%5BDownfall%5D)\n\n"
        f"[Filtered]({SEARCH}?name=+%5BHero%5D&amp;set=THS)\n\n"
        f"[Broad search]({SEARCH}?name=+%5BUnlisted%5D+%5BName%5D)\n\n"
        f"[Printing]({DETAILS}?multiverseid=676)\n\n"
        f"[Selected set]({DETAILS}?name={KNOWN}&set=ARN)\n\n"
        "[Unrelated](https://gatherer.wizards.com.example/Pages/Card/Details.aspx?name=Other)\n\n"
        "![Card image](https://gatherer.wizards.com/Handlers/Image.ashx?name=City&type=card)\n",
        encoding="utf-8",
    )
    output = tmp_path / "site"
    ArchiveBuilder(source, data, output, 1).build()
    html = (output / "en/articles/review/index.html").read_text(encoding="utf-8")
    preview = (
        f'<a href="{CITY}" data-card-name="City in a Bottle" data-card-image="{IMAGE}">'
    )
    assert preview + "Original label</a>" in html
    assert preview + "Old card</a>" in html
    assert (
        'href="https://scryfall.com/search?q=%21%22Some+Unlisted+Card%22">Unknown'
        in html
    )
    assert (
        f'href="{HERO}" data-card-name="Hero&#x27;s Downfall" data-card-image="{IMAGE}">Bracketed'
        in html
    )
    assert f'href="{SEARCH}?name=+%5BHero%5D&amp;set=THS">Filtered' in html
    assert (
        'href="https://scryfall.com/search?q=name%3A%22Unlisted%22+name%3A%22Name%22">Broad search'
        in html
    )
    assert f'href="{DETAILS}?multiverseid=676">Printing' in html
    assert f'href="{DETAILS}?name={KNOWN}&amp;set=ARN">Selected set' in html
    assert (
        'href="https://gatherer.wizards.com.example/Pages/Card/Details.aspx?name=Other"'
        in html
    )
    assert (
        'src="https://gatherer.wizards.com/Handlers/Image.ashx?name=City&amp;type=card"'
        in html
    )
    assert '<script type="module" src="/assets/card-preview.js"></script>' in html
    assert (output / "assets/card-preview.js").is_file()
