"""Exercise structured decks through the normal archive build."""

from pathlib import Path

from ormos.build import ArchiveBuilder


def test_build_preserves_deck_sections_and_serves_the_sample_hand_asset(
    tmp_path: Path,
) -> None:
    """Keep deck data through sanitization and load the script on the deck page."""
    source = tmp_path / "source"
    content = source / "content"
    data = tmp_path / "data"
    output = tmp_path / "site"
    (content / "en/decks").mkdir(parents=True)
    (content / "en/articles").mkdir()
    data.mkdir()
    (content / "en/decks/test-deck.md").write_text(
        """---
id: test-deck
kind: deck
title: Test Deck
---
<section class="archive-deck" data-deck>
<h2>Test Deck</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<ul><li data-quantity="7"><a class="archive-deck-card-name" href="https://scryfall.com/search?q=Forest">Forest</a></li></ul>
</div>
<div class="archive-deck-extra"><div class="archive-deck-section">
<h3>Commander</h3>
<ul><li data-quantity="1">Marwyn, the Nurturer</li></ul>
</div></div>
</div>
</section>
""",
        encoding="utf-8",
    )
    (content / "en/articles/story.md").write_text(
        "---\nid: story\nkind: article\n---\nA story.\n",
        encoding="utf-8",
    )

    ArchiveBuilder(source, data, output, 1).build()

    page = (output / "en/decks/test-deck/index.html").read_text(encoding="utf-8")
    article = (output / "en/articles/story/index.html").read_text(encoding="utf-8")
    assert '<section class="archive-deck" data-deck="">' in page
    assert 'class="archive-deck-main" data-deck-main=""' in page
    assert 'class="archive-deck-extra"' in page
    assert 'class="archive-deck-section"' in page
    assert 'data-quantity="7"' in page
    assert 'class="archive-deck-card-name"' in page
    assert (
        '<script defer src="/assets/sample-hand.js"></script>\n<meta property="og:title"'
        in page
    )
    assert "sample-hand.js" not in article
    assert (
        '<link rel="canonical" href="/en/articles/story">\n\n<meta property="og:title"'
        in article
    )
    assert (output / "assets/sample-hand.js").is_file()
