"""Check the dated Sealed Deck Builder popups and the original deck rules."""

import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.content import ArticleSource
from ormos.paths import site_file, write_new
from ormos.sealed_decks import SealedDecks, _quantities, mark_unknown_decks

_ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(
    not (_ROOT / "content").is_dir(), reason="Sparse checkout omits archived articles"
)
def test_weekly_builders_in_search() -> None:
    """Keep every weekly copy in the column and index only recovered exercises."""
    pools = SealedDecks.read(_ROOT / "data").by_article()
    indexed = set()
    for path in (_ROOT / "content/en/articles").glob("*/*/*-sealed-deck-builder-*.md"):
        article = ArticleSource.read(path).document
        if article.title.startswith("Sealed Deck Builder:"):
            assert article.column_slug == "sealed-deck-builder"
            assert article.column == "Sealed Deck Builder"
            assert path.parent.parent.name == article.column_slug
            assert path == _ROOT / f"content{article.path}.md"
            if not article.search_exclusion:
                indexed.add(article.id)
    assert indexed == pools.keys()


@pytest.mark.skipif(
    not (_ROOT / "content").is_dir(), reason="Sparse checkout omits archived articles"
)
def test_sealed_deck_article_links(tmp_path: Path) -> None:
    """Exercise both image links with the checked-in articles and pool evidence."""
    source = tmp_path / "source"
    data = source / "data"
    data.mkdir(parents=True)
    shutil.copyfile(_ROOT / "data/sealed-decks.json", data / "sealed-decks.json")
    column = "/en/articles/sealed-deck-builder"
    articles = [
        ("2013-03-14", f"{column}/2013/03-14-sealed-deck-builder-3-14-2013"),
        (
            "2013-03-14",
            f"{column}/2013/03-14-sealed-deck-builder-3-14-2013-2",
        ),
        ("2013-12-05", f"{column}/2013/12-05-sealed-deck-builder-12-5-2013"),
        ("2014-01-16", f"{column}/2014/01-16-sealed-deck-builder-1-16-2014"),
        (
            "2014-01-16",
            f"{column}/2014/01-16-sealed-deck-builder-1-16-2014-2",
        ),
        ("2014-03-13", f"{column}/2014/03-13-sealed-deck-builder-3-13-2014"),
        (
            "2014-03-13",
            f"{column}/2014/03-13-sealed-deck-builder-3-13-2014-2",
        ),
    ]
    missing = f"{column}/2013/12-12-sealed-deck-builder-12-12-2013"
    multiple = (
        "/en/articles/event-coverage/2012/03-17-grand-prix-nashville-day-1-coverage"
    )
    preview_only = "/en/articles/event-coverage/2013/12-01-mystery-sealed-build-along"
    for article in [missing, multiple, preview_only, *(path for _, path in articles)]:
        file = f"content{article}.md"
        write_new(source / file, (_ROOT / file).read_text(encoding="utf-8"))
    output = tmp_path / "site"
    ArchiveBuilder(source, data, output, 1).build()
    archive = json.loads((data / "sealed-decks.json").read_bytes())
    pools = {pool["draftid"]: pool for pool in archive["pools"]}
    notice = '<p class="sealed-deck-note" data-pagefind-ignore>The full deck contents are unknown.'
    for article, count in [(missing, 1), (multiple, 2), (preview_only, 1)]:
        html = site_file(output, article).read_text(encoding="utf-8")
        assert html.count(notice) == count
        assert "builder includes" not in html
        assert "sealed-deck/open.js" not in html

    for day, article in articles:
        path = f"/sealed-deck-builder/{day}"
        pool = pools["sealeddeck_" + day.replace("-", "")]
        html = site_file(output, article).read_text(encoding="utf-8")
        assert html.count(f'<a href="{path}"><img') == 2
        assert 'alt="Build Your Deck"' in html
        assert 'href="#"' not in html
        assert 'src="/assets/sealed-deck/open.js"' in html
        assert "Ormos archive note" not in html
        builder = site_file(output, path).read_text(encoding="utf-8")
        assert (
            "cards recovered" not in builder and "contents are unknown" not in builder
        )
        order = json.loads(builder.split('data-pool="', 1)[1].split('"', 1)[0])
        if day == "2013-12-05":
            assert html.count(notice) == 1
            assert html.index(notice) < html.index(f'href="{path}"')
            assert "The builder includes 66 of 84 cards." in html
            assert len(order) == 66 and len(set(order)) == 50
            assert Counter(order) == _quantities(pool)
            assert "Deck 14 · WUG" in builder
            assert 'data-card="373629" data-quantity="3"' in builder
            assert "Thassa, God of the Sea" in builder
            assert "Swan Song" not in builder
        else:
            assert "sealed-deck-note" not in html
            assert len(order) == 84
            assert order == [i for pack in pool["packs"] for i in pack]
            assert 'id="examples"' not in builder
            if day == "2014-01-16":
                assert (
                    "Swan Song" in builder and "Thassa, God of the Sea" not in builder
                )
            elif day == "2013-03-14":
                assert "scryfall.com/card/gtc/58" in builder
                assert "/assets/mana/green-blue.svg" in builder
                assert "/assets/mana/white-black.svg" in builder
                assert "/assets/mana/x.svg" in builder
            else:
                assert "scryfall.com/card/bng/3" in builder
                assert "scryfall.com/card/ths/185" in builder


def test_unknown_pool_notes_in_coverage() -> None:
    """Mark each embedded builder, excluding normal mentions and article links."""
    title = "Grand Prix coverage"
    intro = (
        "<p>A sealed deck builder at the Grand Prix.</p>"
        '<p><a href="#7">Sealed Deck Builder Exercise</a></p>'
        '<p><a href="/en/articles/feature/2013/other">Sealed Deck Builder</a></p>'
    )
    assert mark_unknown_decks(intro, title, None) == intro
    first = '<p><a href="#">Sealed Deck Builder - Try it yourself!</a></p>'
    second = (
        '<p><a href="https://web.archive.org/web/20120421000000/http://www.wizards.com/'
        'magic/sealeddeckbuilder/index.html?draftid=GP">give it a try</a></p>'
    )
    html = mark_unknown_decks(intro + first + second, title, None)
    assert html.startswith(intro)
    assert html.count("The full deck contents are unknown.") == 2
    assert (
        html.index("sealed-deck-note")
        < html.index(first)
        < html.rindex("sealed-deck-note")
    )
    assert html.endswith(second)


def test_sealed_deck_page(tmp_path: Path) -> None:
    """Count copies within each submitted deck and publish only its week's cards."""
    source = tmp_path / "source"
    data = source / "data"
    output = tmp_path / "site"
    article = (
        "/en/articles/sealed-deck-builder/2013/12-05-sealed-deck-builder-12-5-2013"
    )
    path = "/sealed-deck-builder/2013-12-05"
    write_new(
        source / f"content{article}.md",
        f"---\nid: 5r2j1qc7\nkind: article\npath: {article}\npublished: '2013-12-05'\n"
        "title: Sealed Deck Builder\n---\n"
        f"[![Open the Theros Sealed Deck Builder](/preview.jpg)]({path})\n\n"
        f"[![Build Your Deck](/button.jpg)]({path})\n",
    )
    pool = {
        "articles": ["5r2j1qc7"],
        "name": "Theros",
        "draftid": "sealeddeck_20131205",
        "source": "https://example.org/3961106",
        "decks": [
            {"post": "2", "cards": [373629] * 3, "lands": {"Island": 8}},
            {"post": "9a", "cards": [373629] * 2, "lands": {"Island": 6}},
            {"post": "9b", "cards": [373629] * 2, "lands": {"Island": 7}},
        ],
    }
    card = {
        "id": 373629,
        "set": "ths",
        "name": "Lost in a Labyrinth",
        "cost": "U",
        "type": "Instant",
        "text": "Target creature gets -3/-0 until end of turn. Scry 1.",
        "rarity": "Common",
        "number": 52,
        "scryfall": "09aa7744-680f-4c2a-8fa0-9cb0c176ae8f",
    }
    other = {**card, "id": 373701, "name": "Swan Song"}
    archive = {"cards": [card, other], "pools": [pool, {"articles": ["daxgj5j8"]}]}
    write_new(data / "sealed-decks.json", json.dumps(archive))
    ArchiveBuilder(source, data, output, 1).build()

    original = site_file(output, article).read_text(encoding="utf-8")
    assert "The builder includes 3 of 84 cards." in original
    assert original.count(f'<a href="{path}"><img') == 2
    assert 'src="/assets/sealed-deck/open.js"' in original
    assert "builder.js" not in original
    page = site_file(output, path).read_text(encoding="utf-8")
    assert f'href="{article}"' in page
    assert "archive.css" not in page
    assert 'id="SealedDraftSimulator"' in page
    assert 'data-pool="[373629, 373629, 373629]"' in page
    assert 'data-card="373629" data-quantity="3"' in page
    assert "Scry 1." in page
    assert "Swan Song" not in page
    assert "Deck 2 · U" in page and "Deck 3 · U" in page
    assert 'href="https://scryfall.com/card/ths/52"' in page
    assert 'src="/assets/mana/blue.svg"' in page
    for tray in ("MainDeck", "CardPoolWindow", "SideboardTray", "LandsTray"):
        assert f'id="{tray}"' in page
    for prefix in ("CPL", "MD", "SB"):
        assert [int(n) for n in re.findall(f'id="{prefix}_([0-9]+)"', page)] == list(
            range(1, 8)
        )
    assets = output / "assets" / "sealed-deck"
    for name in ("builder.js", "builder.css", "original/SealedDeckBuilder.css"):
        assert f'"/assets/sealed-deck/{name}"' in page
        assert (assets / name).is_file()
    for name in ("cards.js", "drag.js", "open.js"):
        assert (assets / name).is_file()
    images = {
        image
        for css in assets.rglob("*.css")
        for image in re.findall(r"""url\(['"]([^'"]+)""", css.read_text("utf-8"))
    }
    assert len(images) == 97
    for image in images:
        assert re.fullmatch(
            r"https://i\.ormos\.uk/([a-f0-9]{2})/([a-f0-9]{2})/\1\2[a-f0-9]{60}\.(png|jpg)",
            image,
        )
    assert not any(p.suffix in {".png", ".jpg"} for p in assets.rglob("*"))
    assert f"{path}</loc>" in (output / "sitemap-001.xml").read_text(encoding="utf-8")


def test_original_boosters_preserve_duplicates() -> None:
    """Require a full six packs and check any surviving decks against them."""
    packs = [[0, *range(i, i + 13)] for i in range(1, 79, 13)]
    pool = {"draftid": "sealeddeck_20140116", "packs": packs}
    assert _quantities(pool) == Counter([0] * 6 + list(range(1, 79)))
    with pytest.raises(ValueError, match="six boosters"):
        _quantities({**pool, "packs": packs[:-1]})
    with pytest.raises(ValueError, match="exceed"):
        _quantities({**pool, "decks": [{"cards": [1, 1]}]})


def test_sealed_deck_rules() -> None:
    """Check the builder's seven columns, hide buttons, land suggestions and export."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required to test deck building")
    script = _ROOT / "src/ormos/assets/sealed-deck/cards.js"
    subprocess.run(
        [node, "--input-type=module"],
        check=True,
        timeout=10,
        text=True,
        input=script.read_text(encoding="utf-8")
        + """
import assert from "node:assert/strict";

function card(name, cost, type, rarity = "Common") {
  return { name, ...cardInfo({ cost, type, rarity }) };
}
const creature = card("Nylea's Disciple", "2GG", "Creature");
const land = card("Unknown Shores", "", "Land");
const spell = card("Lost in a Labyrinth", "U", "Instant");
const gold = card("Polis Crusher", "2RG", "Creature", "Rare");
const god = card("Thassa, God of the Sea", "2U", "Legendary Enchantment Creature", "Mythic");
const pitFight = card("Pit Fight", "1(R/G)", "Instant");
assert.equal(pitFight.cmc, 2);
assert.equal(pitFight.color, "RG");
assert.equal(card("Killing Glare", "XB", "Instant").cmc, 1);
assert.deepEqual(suggestLands([pitFight, spell]), [0, 38, 0, 0, 0]);
const bounce = card("Ætherize", "3U", "Instant");
const aura = card("Way of the Thief", "3U", "Enchantment");
assert.deepEqual(sortCards([bounce, aura], "COL")[1], [aura, bounce]);
const pool = [creature, land, spell, gold, creature, god];
assert.deepEqual(sortCards(pool, "COL"), [[], [spell, god], [], [], [creature, creature], [land], [gold]]);
assert.deepEqual(sortCards(pool, "TYPE")[0], [god, creature, creature, gold]);
assert.deepEqual(sortCards(pool, "CMC")[0], [spell, land]);
assert.deepEqual(sortCards(pool, "RARITY").map(stack => stack.length), [2, 1, 1, 0, 0, 1, 1]);
assert.equal(isHidden(gold, new Set(["R"])), false);
assert.equal(isHidden(gold, new Set(["R", "G"])), true);
assert.equal(isHidden(god, new Set(["Cr"])), true);
assert.equal(isHidden(god, new Set(["O"])), true);
assert.equal(isHidden(land, new Set(["O"])), true);
assert.deepEqual(suggestLands([land]), [0, 0, 0, 0, 0]);
assert.deepEqual(suggestLands([spell, creature, land]), [0, 13, 0, 0, 24]);
const deck = decklist(pool, { Forest: 8, Plains: 0 });
assert.deepEqual([...deck.Lands], [["Forest", 8], ["Unknown Shores", 1]]);
assert.equal(deck.Creatures.get("Nylea's Disciple"), 2);
assert.deepEqual([...deck["Other Spells"]], [["Lost in a Labyrinth", 1]]);
""",
    )
