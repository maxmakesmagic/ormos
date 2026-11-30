"""Check the shared HTML layout and its article template."""

from pathlib import Path
from textwrap import dedent

from ormos.content import ArticleSource, Document, render_body
from ormos.html import PUBLIC_ARCHIVE_ORIGIN, render_page


def test_card_frame_keeps_the_original_link_and_caption() -> None:
    """Keep the card frame class through HTML sanitization."""
    html = render_body(
        '<figure class="card-frame" onclick="discard()">'
        '<a href="https://cards.example/lotus">'
        '<img src="https://i.ormos.uk/lotus.jpg" alt="Black Lotus"></a>'
        "<figcaption><em>Black Lotus</em></figcaption></figure>"
    )

    assert '<figure class="card-frame">' in html
    assert '<a href="https://cards.example/lotus"><img ' in html
    assert 'alt="Black Lotus"></a>' in html
    assert "<figcaption><em>Black Lotus</em></figcaption>" in html
    assert "onclick" not in html


def test_page_template_renders_shared_metadata() -> None:
    """Render the canonical link, page title, and common layout."""
    page = render_page("page.html", "Example", "/example")

    assert '<link rel="canonical" href="/example">' in page
    assert "<title>Example · Ormos</title>" in page
    assert '<main id="main" tabindex="-1"></main>' in page
    assert '<meta property="og:' not in page


def test_article_template_renders_metadata_and_clean_body(tmp_path: Path) -> None:
    """Use article metadata for previews and keep the body markup and search hooks."""
    source = tmp_path / "article.md"
    source.write_text(
        dedent("""\
        ---
        id: example
        kind: article
        lang: fr
        path: /fr/articles/feature/2024/example
        title: 'Teferi "quoted" & <cards>'
        published: '2024-07-17'
        column_slug: feature
        column: Feature
        description: 'A "preview" & <summary>'
        image: https://media.ormos.uk/example.jpg?x=1&y=2
        authors:
          - slug: example-author
            name: Alice & Bob
            byline: Alice & Bob, guest designers
        archive_source:
          wayback_url: https://example.org/capture?x=1&y=2
        ---
        Some **article text**.

        <script>discard this block</script>

        <div class="image-reveals">
        <details><summary onclick="discard()"><img src="https://media.ormos.uk/example.jpg" alt="Card" data-unused="remove"></summary>
        <p>Card name</p></details>
        </div>
        """),
        encoding="utf-8",
    )
    page = ArticleSource.read(source).render()
    head = page.split("</head>", 1)[0]
    url = PUBLIC_ARCHIVE_ORIGIN + "/fr/articles/feature/2024/example"

    assert '<html lang="fr">' in page
    assert '<link rel="canonical" href="/fr/articles/feature/2024/example">' in head
    assert '<meta property="og:type" content="article">' in head
    assert '<meta property="og:site_name" content="Ormos">' in head
    assert f'<meta property="og:url" content="{url}">' in head
    assert (
        'property="og:title" content="Teferi &quot;quoted&quot; &amp; &lt;cards&gt;"'
        in head
    )
    assert (
        'property="og:description" content="A &quot;preview&quot; &amp; &lt;summary&gt;"'
        in head
    )
    assert (
        'property="og:image" content="https://media.ormos.uk/example.jpg?x=1&amp;y=2"'
        in head
    )
    assert 'property="article:published_time" content="2024-07-17"' in head
    assert 'property="article:section" content="Feature"' in head
    assert "<article data-pagefind-body>" in page
    assert '<h1 data-pagefind-meta="title">Teferi' in page
    assert (
        'data-pagefind-meta="author"><a href="/fr/authors/example-author">Alice &amp; Bob, guest designers</a>'
        in page
    )
    assert (
        '<a href="/fr/articles/feature" data-pagefind-meta="column">Feature</a>' in page
    )
    assert '<time datetime="2024-07-17">17 July 2024</time>' in page
    assert (
        '<div class="article-body"><p>Some <strong>article text</strong>.</p>' in page
    )
    assert "<script>" not in page
    assert '<div class="image-reveals">' in page
    assert '<details><summary><img loading="lazy" decoding="async"' in page
    assert "<p>Card name</p></details>" in page
    assert "onclick" not in page
    assert "data-unused" not in page
    footer = page.partition('<footer class="article-footer" data-pagefind-ignore>')[2]
    footer = footer.partition("</footer>")[0]
    assert '<a href="/id/example">Permanent link</a>' in footer
    assert (
        '<a href="https://github.com/maxmakesmagic/ormos/blob/main/'
        'content/fr/articles/feature/2024/example.md">View Markdown</a>' in footer
    )
    assert (
        '<a href="https://example.org/capture?x=1&amp;y=2" rel="nofollow">Archived capture</a>'
        in footer
    )


def test_article_template_handles_missing_preview_metadata() -> None:
    """Use the known author when no description exists and omit unknown fields."""
    document = Document.read(
        {
            "id": "results",
            "kind": "event",
            "path": "/en/events/2024/challenge/results",
            "title": "Results",
            "published": "1970-01-01",
            "authors": [{"slug": "alice", "name": "Alice"}],
        }
    )
    page = ArticleSource(
        document, "", event_code="modern_challenge", image_url="/relative.jpg"
    ).render()

    assert '<meta property="og:description" content="By Alice">' in page
    assert 'property="og:image"' not in page
    assert 'property="article:published_time"' not in page
    assert 'property="article:section"' not in page
    assert (
        '<a href="/en/events/2024/challenge" data-pagefind-meta="event">modern challenge</a>'
        in page
    )


def test_reprint_links_to_original_and_keeps_its_publication_day() -> None:
    """Link the original edition while retaining the current article date."""
    original = "/en/articles/feature/2014/original"
    document = Document.read(
        {
            "id": "reprint",
            "kind": "article",
            "path": "/en/articles/feature/2014/reprint",
            "published": "2014-12-22",
            "reprint_of": {"path": original, "published": "2014-06-16"},
        }
    )
    page = ArticleSource(document, "Reprinted article.").render()
    assert '<meta property="article:published_time" content="2014-12-22">' in page
    assert '<time datetime="2014-12-22">22 December 2014</time>' in page
    assert (
        f'Originally published <a href="{original}">'
        '<time datetime="2014-06-16">16 June 2014</time></a>' in page
    )
