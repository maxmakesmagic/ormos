"""Check the shared HTML layout and its article template."""

from pathlib import Path
from textwrap import dedent

from ormos.content import ArticleSource, Document, render_body
from ormos.html import PUBLIC_ARCHIVE_ORIGIN, render_page
from ormos.sqlite_search import page_text


def test_archived_email_keeps_the_label_and_opens_a_blank_draft(tmp_path: Path) -> None:
    """Keep recipients and subject lines in the Markdown source only."""
    markdown = (
        '<table><tr><td><a href="mailto:" '
        'data-archived-email="store@example.org?subject=Draft">Email</a></td></tr></table>'
    )
    body = render_body(markdown)
    assert '<td><a href="mailto:">Email</a></td>' in body
    assert "data-archived-email" not in body and "store@example.org" not in body
    page = tmp_path / "table.html"
    page.write_text(f"<main>{body}</main>", encoding="utf-8")
    assert page_text(page) == "Email"


def test_archived_email_handles_visible_addresses_and_automatic_links() -> None:
    """A printed address stays readable and produces only one link."""
    body = render_body(
        'Contact <a href="mailto:" data-archived-email="store@example.org">'
        "Store: store@example.org</a>, editor@example.org or "
        "[staff](mailto:other@example.org?subject=Reports). [Events](/events)"
    )
    assert body.strip() == (
        '<p>Contact <a href="mailto:">Store: store@example.org</a>, '
        '<a href="mailto:">editor@example.org</a> or '
        '<a href="mailto:">staff</a>. <a href="/events">Events</a></p>'
    )


def test_article_audio_player() -> None:
    """Allow native playback controls without reintroducing the old iframe."""
    document = Document.read(
        {
            "id": "commentary",
            "kind": "article",
            "path": "/en/articles/feature/2015/commentary",
            "title": "Commentary",
        }
    )
    url = "https://media.ormos.uk/clip.mp3"
    body = (
        f'<audio src="{url}" controls preload="metadata" aria-label="Commentary" '
        'autoplay onplay="discard()"></audio>\n\n'
        f'<iframe src="{url}"></iframe>'
    )
    page = ArticleSource(document, body).render()

    assert f'<audio src="{url}"' in page
    assert 'aria-label="Commentary"' in page and 'preload="metadata"' in page
    assert "controls" in page
    assert "autoplay" not in page and "onplay" not in page and "<iframe" not in page
    assert "media-src 'self' https://media.ormos.uk" in page
    assert "media-src" not in ArticleSource(document, "Text only").render()


def test_youtube_player_keeps_a_link_and_discards_archived_frames() -> None:
    """Offer playback only for marked links. Keep ordinary links and pages unchanged."""
    document = Document.read(
        {
            "id": "trailer",
            "kind": "article",
            "path": "/en/articles/arcana/2012/trailer",
            "title": "Trailer",
        }
    )
    url = "https://www.youtube.com/watch?v=NiaDSWzY9HM&amp;t=42"
    link = f'<a class="youtube-video" href="{url}">Return to Ravnica</a>'
    frame = '<iframe src="https://www.youtube.com/embed/NiaDSWzY9HM"></iframe>'
    page = ArticleSource(document, link + frame).render()

    assert link in page
    assert 'src="/assets/youtube.js"' in page
    assert "frame-src https://www.youtube-nocookie.com" in page
    assert "<iframe" not in page
    for body in (frame, f"[Trailer]({url})", "Text only"):
        ordinary = ArticleSource(document, body).render()
        assert "frame-src" not in ordinary
        assert "youtube.js" not in ordinary
        assert "<iframe" not in ordinary


def test_image_map_keeps_links_and_labels_without_archived_scripts() -> None:
    """Keep the map usable as a list of links before the artwork loads."""
    document = Document.read(
        {
            "id": "champs",
            "kind": "article",
            "path": "/en/articles/champs",
            "title": "Champs",
        }
    )
    body = (
        '<div class="image-map-pair"><span class="image-map" data-list-label="Results">'
        '<img src="/map.jpg" alt="Champs">'
        '<a href="/decks" data-coords="1,2,3,4,5,6" onclick="discard()">Ohio</a>'
        '<span data-coords="6,7,8,9">Kansas</span>'
        '<a href="javascript:discard()">Old link</a></span></div>'
    )
    page = ArticleSource(document, body).render()
    assert 'class="image-map-pair"' in page
    assert 'class="image-map" data-list-label="Results"' in page
    assert 'href="/decks" data-coords="1,2,3,4,5,6">Ohio</a>' in page
    assert '<span data-coords="6,7,8,9">Kansas</span>' in page
    assert "discard()" not in page
    assert '<script type="module" src="/assets/image-map.js"></script>' in page
    assert "image-map.js" not in ArticleSource(document, "Text only").render()


def test_random_pages_keep_the_text_and_draw_order_without_inline_scripts() -> None:
    """Keep every page readable and load the random picker only where needed."""
    document = Document.read(
        {"id": "book", "kind": "article", "path": "/en/articles/book", "title": "Book"}
    )
    body = (
        '<div class="random-pages">\n'
        '<figure><a href="#pages"><img src="/cover.jpg" alt="Book"></a></figure>\n'
        '<p><a href="#pages">Read all pages</a></p>\n'
        '<div id="pages">\n'
        '<section id="one" data-draws="1 2" onclick="discard()">\n\n### First\n\n</section>\n'
        '<section id="two" data-draws="2 2" hidden>\n\n### Secret\n\n</section>\n'
        "</div>\n</div>"
    )
    page = ArticleSource(document, body).render()
    assert '<div class="random-pages">' in page
    assert '<a href="#pages">Read all pages</a>' in page
    assert '<section id="one" data-draws="1 2">' in page and "<h3>First</h3>" in page
    assert '<section id="two" data-draws="2 2">' in page and "<h3>Secret</h3>" in page
    assert "discard()" not in page
    assert '<script type="module" src="/assets/associated-pages.js"></script>' in page
    assert "associated-pages.js" not in ArticleSource(document, "Text only").render()


def test_section_tabs_keep_links_and_bodies_without_javascript() -> None:
    """Let readers follow the section links with or without the tab script."""
    document = Document.read(
        {
            "id": "player",
            "kind": "article",
            "path": "/en/articles/player",
            "title": "Player",
        }
    )
    body = (
        '<div class="archive-profile"><dl><dt>Class of</dt><dd>2005</dd></dl></div>\n\n'
        '<div class="archive-tabs" onclick="discard()">\n'
        '<a href="#profile">Profile</a>\n<a href="#statistics">Statistics</a>\n</div>\n\n'
        '<section id="profile">\n\n## Profile\n\n**Biography**\n\n</section>\n\n'
        '<section id="statistics" hidden>\n\n## Statistics\n\nResults\n\n</section>'
    )
    page = ArticleSource(document, body).render()
    assert '<div class="archive-profile"><dl>' in page
    assert '<div class="archive-tabs">' in page
    assert '<a href="#statistics">Statistics</a>' in page
    assert '<section id="profile">' in page and "<strong>Biography</strong>" in page
    assert '<section id="statistics">' in page and "<p>Results</p>" in page
    assert "discard()" not in page
    assert '<script type="module" src="/assets/section-tabs.js"></script>' in page
    assert "section-tabs.js" not in ArticleSource(document, "Text only").render()


def test_reveal_keeps_the_answer_and_needs_no_script_for_a_summary() -> None:
    """Keep the answer inside a native disclosure that starts closed."""
    document = Document.read(
        {"id": "quiz", "kind": "article", "path": "/en/articles/quiz", "title": "Quiz"}
    )
    body = (
        '<details class="reveal" open onclick="discard()">\n'
        "<summary>See answer</summary>\n\n"
        "The answer is **Akroma**.\n\n</details>"
    )
    page = ArticleSource(document, body).render()
    assert '<details class="reveal">' in page
    assert "<summary>See answer</summary>" in page
    assert "<p>The answer is <strong>Akroma</strong>.</p>" in page
    assert "discard()" not in page
    assert "reveal.js" not in page


def test_reveal_preserves_links_and_groups_but_discards_archived_scripts() -> None:
    """Keep the controls usable as fragment links when JavaScript is off."""
    document = Document.read(
        {"id": "quiz", "kind": "article", "path": "/en/articles/quiz", "title": "Quiz"}
    )
    body = (
        '<table><tr><td><a href="#back" data-hide="front" data-show="caption" '
        'onclick="discard()">Turn over</a></td></tr></table>\n\n'
        '<div id="front" data-reveal="open">Question</div>\n\n'
        '<div id="back" data-reveal="closed" hidden>Answer</div>\n\n'
        '<div id="caption" data-reveal="closed">Caption</div>\n\n'
        '<div data-reveal="discard()"><script>legacy()</script></div>'
    )
    page = ArticleSource(document, body).render()
    assert 'href="#back" data-hide="front" data-show="caption">Turn over</a>' in page
    assert '<div id="front" data-reveal="open">Question</div>' in page
    assert '<div id="back" data-reveal="closed">Answer</div>' in page
    assert "discard()" not in page
    assert "<script>legacy()" not in page
    assert '<script type="module" src="/assets/reveal.js"></script>' in page
    assert "reveal.js" not in ArticleSource(document, "Text only").render()


def test_drop_caps_preserve_the_opening_word_and_markdown() -> None:
    """A drop cap can follow an introduction or begin a later section."""
    html = render_body(
        dedent("""\
        *Editor's note.*

        <div class="drop-cap">

        Welcome to [**Magic** Academy](/academy).

        </div>

        Next paragraph.

        <table><tr class="illustrated-row">
        <td><p class="drop-cap" style="display:none">Later.</p></td>
        <td><img src="/illustration.jpg" alt="Illustration"></td>
        </tr></table>
        """)
    )

    assert "<p><em>Editor's note.</em></p>" in html
    assert '<div class="drop-cap">\n<p>Welcome to <a href="/academy">' in html
    assert "<strong>Magic</strong> Academy</a>.</p>\n</div>" in html
    assert "<p>Next paragraph.</p>" in html
    assert '<tr class="illustrated-row">' in html
    assert '<p class="drop-cap">Later.</p>' in html
    assert "style=" not in html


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


def test_card_frame_border_and_size() -> None:
    """Keep the original border color on both full cards and thumbnails."""
    html = render_body(
        '<figure class="card-frame" data-border="white"><img src="/card.jpg"></figure>'
        '<table><tr><td><figure class="card-frame" data-border="silver" '
        'data-size="small"><img src="/thumb.jpg"></figure></td></tr></table>'
        '<figure class="card-frame" data-border="red" data-size="large"></figure>'
    )

    assert '<figure class="card-frame" data-border="white">' in html
    assert (
        '<td><figure class="card-frame" data-border="silver" data-size="small">' in html
    )
    assert '<figure class="card-frame"></figure>' in html


def test_wallpaper_keeps_the_preview_link_and_download_list() -> None:
    """The preview can link to a file outside the list of sizes."""
    html = render_body(
        dedent("""\
        <div class="archive-wallpaper" style="display:none">
          <figure>
            <a href="/large.jpg"><img src="/preview.jpg" alt="Wallpaper"></a>
            <ul>
              <li><a href="/small.jpg">800x600 pixels</a></li>
              <li><a href="/phone.jpg">320x480 pixels (iPhone)</a></li>
            </ul>
          </figure>
          <figure class="card-frame"><img src="/card.jpg" alt="Card"></figure>
        </div>
        """)
    )

    assert '<div class="archive-wallpaper">' in html
    assert '<a href="/large.jpg"><img ' in html
    assert '<li><a href="/small.jpg">800x600 pixels</a></li>' in html
    assert '<li><a href="/phone.jpg">320x480 pixels (iPhone)</a></li>' in html
    assert '<figure class="card-frame"><img ' in html


def test_illustrated_links_and_wrapped_images() -> None:
    """Preserve known image layouts and leave ordinary inline images alone."""
    html = render_body(
        dedent("""\
        <img class="archive-float-right" src="/art.jpg" alt="Landscape"> A story.

        [<img class="archive-float-left" src="/card.jpg" alt="Card"> Preview](/story)

        <div class="archive-image-links">

        [![Orb](/orb.jpg)<br>Orb of Insight](/orb)

        </div>

        <div class="archive-section-links" style="display:none">

        [![](/dragon.png)Prerelease Primer](/primer) [![](/mage.png)FAQ](/faq)

        </div>

        <img class="unrelated" src="/mana.gif" alt="Mana"> Cost
        """)
    )
    assert (
        'class="archive-float-right" src="/art.jpg" alt="Landscape"> A story.' in html
    )
    assert 'class="archive-float-left" src="/card.jpg" alt="Card"> Preview</a>' in html
    assert '<div class="archive-image-links">' in html
    assert '<a href="/orb"><img ' in html
    assert 'alt="Orb"><br>Orb of Insight</a>' in html
    assert '<div class="archive-section-links">' in html
    assert 'alt="">Prerelease Primer</a> <a href="/faq"><img ' in html
    assert 'alt="Mana"> Cost' in html
    assert "unrelated" not in html
    assert "display:none" not in html


def test_missing_image_captions_stay_out_of_search(tmp_path: Path) -> None:
    """Show the placeholder in the article without changing the searchable text."""
    document = Document.read(
        {
            "id": "coverage",
            "kind": "article",
            "path": "/en/articles/feature/2003/coverage",
            "title": "Coverage",
        }
    )
    article = tmp_path / "index.html"
    article.write_text(ArticleSource(document, "The finals.").render())
    expected = page_text(article)
    for side, caption in (("left", "画像未収録"), ("right", "Image unavailable")):
        body = (
            f'<figure class="archive-missing-image-{side}">'
            '<img src="/assets/missing-image.svg" alt="">'
            f"<figcaption>{caption}</figcaption></figure>\n\nThe finals."
        )
        page = ArticleSource(document, body).render()
        assert f'class="archive-missing-image-{side}"' in page
        assert f"<figcaption>{caption}</figcaption>" in page
        article.write_text(page)
        assert page_text(article) == expected


def test_illustrated_story_preserves_the_sidebar_and_renders_markdown() -> None:
    """Keep the original portrait captions beside the story text."""
    html = render_body(
        dedent("""\
        <div class="illustrated-story" style="display:none">
        <div><a href="/chapter.pdf">Sample chapter</a></div>
        <div class="story-art">
        <figure><img src="/art.jpg" alt="Illus by Mark Zug"><figcaption>Kamahl</figcaption></figure>
        </div>
        <div>

        The story continues in the novel *Odyssey*.

        </div>
        </div>
        """)
    )

    assert '<div class="illustrated-story">' in html
    assert '<div class="story-art">' in html
    assert "<figcaption>Kamahl</figcaption>" in html
    assert "<p>The story continues in the novel <em>Odyssey</em>.</p>" in html


def test_picture_puzzle_keeps_both_images_and_the_answer_link() -> None:
    """Leave the puzzle closed until the reader opens it."""
    html = render_body(
        dedent("""\
        <details class="picture-puzzle" open>
        <summary onclick="discard()">
        <span><img src="/clue.jpg" alt="Clue"><em>Click to see the answer</em></span>
        <span><img src="/answer.jpg" alt="Answer"><em>Show the clue again</em></span>
        </summary>

        [Card name](/card)

        </details>
        """)
    )

    assert '<details class="picture-puzzle">' in html
    assert "<summary>" in html
    assert html.count("<span><img ") == 2
    assert '<p><a href="/card">Card name</a></p>' in html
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
    source = tmp_path / "fr/articles/feature/2024/example.md"
    source.parent.mkdir(parents=True)
    source.write_text(
        dedent("""\
        ---
        id: example
        kind: article
        lang: fr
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

        | Rank | Name |
        | ---- | ---- |
        | 1    | Alice |
        | 2    | Bob |

        <script>discard this block</script>

        <div class="image-reveals">
        <details><summary onclick="discard()"><img src="https://media.ormos.uk/example.jpg" alt="Card" data-unused="remove"></summary>
        <p>Card name</p></details>
        </div>
        """),
        encoding="utf-8",
    )
    page = ArticleSource.read(source, tmp_path).render()
    head = page.split("</head>", 1)[0]
    url = PUBLIC_ARCHIVE_ORIGIN + "/fr/articles/feature/2024/example"

    assert '<html lang="fr">' in page
    assert '<script type="module" src="/assets/column-sort.js"></script>' in head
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
    assert "<h1>Teferi" in page
    assert (
        '<span>By <a href="/fr/authors/example-author">Alice &amp; Bob, guest designers</a></span>'
        in page
    )
    assert '<a href="/fr/articles/feature">Feature</a>' in page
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
    assert '<a href="/en/events/2024/challenge">modern challenge</a>' in page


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


def test_presentation_date_keeps_the_actual_publication_day() -> None:
    """Label the presentation date and publish the actual date in the metadata."""
    document = Document.read(
        {
            "id": "preview",
            "kind": "article",
            "path": "/en/articles/makingmagic/2007/02-26-preview",
            "published": "2007-02-26",
            "presentation_date": "1993-12-06",
        }
    )
    page = ArticleSource(document, "Article text.").render()

    assert '<meta property="article:published_time" content="2007-02-26">' in page
    assert 'Published <time datetime="2007-02-26">26 February 2007</time>' in page
    assert 'Presented as <time datetime="1993-12-06">6 December 1993</time>' in page


def test_italic_titles_keep_plain_page_metadata() -> None:
    """Render publisher italics in the heading and keep the machine title plain."""
    metadata = {
        "id": "nights",
        "kind": "article",
        "path": "/en/articles/feature/2004/nights",
        "title": "Nights of the Round Table",
    }
    for title_fields in (
        {"display_title": "<i>Nights</i> of the Round Table"},
        {"title": "<i>Nights</i> of the Round Table"},
    ):
        document = Document.read(metadata | title_fields)
        page = ArticleSource(document, "Article text.").render()
        assert document.title == "Nights of the Round Table"
        assert "<h1><i>Nights</i> of the Round Table</h1>" in page
        assert "<title>Nights of the Round Table · Ormos</title>" in page
        assert 'property="og:title" content="Nights of the Round Table"' in page


def test_italic_title_escapes_unrelated_markup() -> None:
    """Limit the title markup to paired italic tags."""
    document = Document.read(
        {
            "id": "example",
            "kind": "article",
            "path": "/en/articles/example",
            "title": '<i>Nights & Day</i> <img src=x> <i onclick="run()">Other</i>',
        }
    )
    html = ArticleSource(document, "").render()
    assert (
        "<h1><i>Nights &amp; Day</i> "
        "&lt;img src=x&gt; &lt;i onclick=&quot;run()&quot;&gt;Other&lt;/i&gt;</h1>"
    ) in html


def test_italic_title_with_a_line_break() -> None:
    """Preserve the archived heading break and space the plain title."""
    document = Document.read(
        {
            "id": "secretist",
            "kind": "article",
            "path": "/en/articles/example",
            "title": "<i>Return to Ravnica: <br/>The Secretist</i>, Part One",
        }
    )
    page = ArticleSource(document, "").render()
    assert document.title == "Return to Ravnica: The Secretist, Part One"
    assert "<i>Return to Ravnica: <br>The Secretist</i>, Part One</h1>" in page
