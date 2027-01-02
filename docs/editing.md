# Editing the archive

The archive stores article and event pages as Markdown files in [`content/`](../content/). Each file starts with a YAML header. [Build the site locally](building.md) to preview changes.

## Markdown file locations

From the root of a full checkout, run `uv run --locked python -m ormos.check_paths`. The command reads every Markdown file under `content/` and reports files whose locations disagree with their YAML headers. The archive build on GitHub also [checks download links](#media-links).

The file location gives the page its URL. For example, `content/en/articles/wallpapers/2003/08-29-ancient-tomb.md` publishes at `/en/articles/wallpapers/2003/08-29-ancient-tomb`. Omit the top-level `path` from the header. Keep paths to other pages in `reprint_of` and `associated_pages`.

For articles, use the language, `column_slug` and publication year for the directories. Use `undated` if the publication date is unknown. For coverage under `content/<language>/events/<year>/<event-code>/`, use the year of the event, even if Wizards published the coverage the following year.

When you move a file, keep its ID. Update internal links and Wizards URL mappings. Replace the old URL in its existing position in `data/search-plan.json`. Redirect the old URL in `data/redirects.jsonl` and update any earlier redirects to point directly to the new URL.

## Preserve an old email link

Keep the original label. Put the part of the old URL after `mailto:` in
`data-archived-email`, including any subject line. Escape quotes and ampersands
as HTML. Leave the recipient out of `href`.

```html
<a href="mailto:" data-archived-email="store@example.org">Email</a>
```

The Markdown is public on GitHub. The site removes the attribute and the link
opens a blank draft. If the original text showed the address, keep it visible.
The same rule applies to addresses that Markdown turns into links automatically.

## Add an archivist's note

Use an archivist's note to explain a gap or a reconstruction. Keep any editor's notes that Wizards published in the original text. Leave a blank line on each side of the note text so Markdown links work.

```markdown
<div class="archive-note">

We recovered the grid and all 76 clues.

</div>
```

The builder adds the label “Archivist:” and excludes the box from search.

## Language editions

Set `lang` to the language of the page. The original import recorded its guess in `detected_lang` and `metadata_evidence.*.lang_detected`. Keep those fields and the language in each source record.

Read the prose first. For standings, pairings and decklists, use the title, table headings and result labels. Ignore player names, card names and the language of the deck controls. Wizards sometimes served the same table at several language URLs. A different sort order or URL alone does not make a translation.

For a confirmed translation, set `translation_of` to the original article’s permanent ID. For example, [Stämme im Heim](../content/de/articles/makingmagic/2002/09-23-tribals-in-your-court.md) uses `translation_of: xdfv89sn` to link to [Tribal’s in Your Court](../content/en/articles/makingmagic/2002/09-23-tribals-in-your-court.md). Keep each edition’s own ID, language, title, credits and publication date.

Ormos links the editions on each page. Browse lists group only the editions that belong in that list. Each edition stays in the search index for its language.

## Article credits and dates

List writers under `authors` and translators under `translated_by` in the article header. Both lists use `slug` and `name` to link to a person's profile. If the original credit differs from the profile name, add `byline` to that person's entry.

For a joint credit, list each author separately in the original order. To keep wording such as “Blake Rasmussen and Alison Lührs”, set `display_byline` on the article to that text. Ormos links each name it finds in the credit. If the original uses a label such as “Compiled by”, set `byline_prefix` to that label.

If a team credit names the writers only in the article body, include them in `authors` so the article appears on their profiles too.

A profile lists translations separately from articles the person wrote. Each translation links to the original writer's profile. The author search filter only includes writers.

Use `published` for the actual publication date. Set `presentation_date` if the article uses a different date as part of its premise.

## Author profiles

The global and language-specific pages for an author share one entry in [`data/author-profiles.jsonl`](../data/author-profiles.jsonl). Use the author's `slug` from the article header. Copy a short passage from the original biography into `bio` as plain text. Set `lang` if the text is in a language other than English.

Link `source` to the article in Ormos if it includes the biography. Use the article's publication date for `date`. For a Wizards author page, use the date of the profile update. For a Wayback link, use the capture date. The profile shows the year so readers can place the description in context.

If the author wrote under other names, list them in `also_credited_as`. Keep each article's original `byline` and point all the credits to the same profile. Redirect any old profile URLs directly to that profile in `data/redirects.jsonl`.

If a credit drops a diacritic, use the correct spelling in the byline. Keep the source spelling in `metadata_evidence.byline_spellings`.

## Articles with several parts

To group related article pages, list their canonical paths under `associated_pages` in the introduction's header. Author listings group the pages under the introduction.
To send readers to a random branch, add `data-random-branch` to the introduction's start link. Give the link an `href` to a starting branch so it also works without JavaScript.

## Event names

Each line in `data/event-names.jsonl` records an event code, a display name, and the archive path that supports the name.
Use `Grand Prix <place> <year>` and `Pro Tour <name> <year>`. Put any edition qualifier before the year. Use the year when the event took place.

## YouTube players

For a video that Wizards embedded in an article, put a link at the original player position.

```html
<a class="youtube-video" href="https://www.youtube.com/watch?v=NiaDSWzY9HM">Return to Ravnica Trailer</a>
```

Use `&amp;t=90` to start at 90 seconds. Keep any playlist ID in `&amp;list=…`.
For a whole playlist, use `https://www.youtube.com/playlist?list=…`.

The reader can open the link directly or press Play to load YouTube on the page. Keep ordinary links to YouTube as Markdown links.

## Flash players

Flash uses the pinned Ruffle package installed by `npm ci`. The Flash catalog in `data/flash.json` records the SHA-256 hashes for movies on `media.ormos.uk` and puzzle images on `i.ormos.uk`.
To place a Flash player in an article, add `![Animation name](/flash/<catalog-id>)` as a separate paragraph.
Add a `poster_url` to the catalog entry if readers open the embedded player from a preview image.

If a movie only survives inside a ZIP or StuffIt file, list the downloads in `archive_urls` instead of `original_urls`. Give the extracted movie a `filename` that ends in `.swf`.

## Card images

Use a `card-frame` figure in Markdown to add a frame around a card image.
Keep an original card link around the image when available. Add a `figcaption` if the archive records a caption.

The default border is black. For a white or silver border, add `data-border="white"` or `data-border="silver"` to the figure.
For a Card of the Day thumbnail, add `data-size="small"`. You can use this size with any border color.

```html
<figure class="card-frame">
  <img src="https://i.ormos.uk/..." alt="Card name">
</figure>
```

## Drop caps

If the original page used a large initial, wrap that paragraph in a `drop-cap` div. Keep the whole word in the text. Leave a blank line inside each tag so Markdown links and emphasis still work.

```markdown
<div class="drop-cap">

Welcome back!

</div>
```

Inside an HTML table, use `<p class="drop-cap">` on the paragraph itself. If a row places an illustration beside the text, use `<tr class="illustrated-row">` so the two fit on a narrow screen. Keep data tables unchanged.

## Restore image layout

Use the captured page to decide where the text belongs. For an illustration with text wrapped around it, put an `<img>` at the start of the paragraph. Use `class="archive-float-left"` or `class="archive-float-right"` to match the original side. Keep the image dimensions and alt text. Leave inline symbols such as mana costs in the text.

For a row of thumbnails with labels underneath, put each link in its own paragraph inside `<div class="archive-image-links">`. Keep the `<br>` inside the link between the image and its label. See [Eventide](../sets/eventide/minisite/explore.md).

For a wallpaper and a card, put two figures inside `<div class="archive-wallpaper">` in their original order. Keep the linked preview and the list of sizes together in one figure. The preview can link to a file outside the list. Put the card and any caption in the other figure. On narrow screens the downloads come first. See [Yavimaya Wurm](../content/en/articles/arcana/2010/08-13-wallpaper-of-the-week-yavimaya-wurm.md).

For the illustrated buttons on product pages, put a row of links in one paragraph inside `<div class="archive-section-links">`. Leave a blank line between the paragraph and each div tag so the builder parses the Markdown. See [Shadows over Innistrad](../sets/shadows-over-innistrad/index.md).

## Search index

To keep a page out of title and full-text searches, give the reason in its YAML header.

```yaml
search_exclusion: The archive has no cards for this week's sealed pool.
```

The reason must be nonempty text. It stays in the source. Readers can still browse to the page or open its URL. Keep its path in `data/search-plan.json`.

For Sealed Deck Builder articles, remove `search_exclusion` from each copy of the exercise when you restore even a partial pool in `data/sealed-decks.json`.

The builder compares `data/search-plan.json` with the canonical page URLs. It rejects missing, unknown and repeated paths. Keep existing paths in order. When you add a page, append its path to a shard or add a shard for it.

## Magic Online histories

The Vanguard and Player Rewards columns list versions by the first known capture. Add a `history` block to each version. For example, the November 2026 rewards list uses

```yaml
history:
  series: player-rewards
  first_seen: '2026-11-17'
  effective: '2026-11-02'
```

Use `vanguard` for the Vanguard FAQ. Omit `effective` if the page gives no effective date. If the publication date is unknown, keep `published: null` and place the file in `undated/`. The original 2005 FAQ stays in its own column and appears in both listings.

A column with `history.series` matching its slug gets table search and version navigation automatically. To include pages without a `history` block, such as an announcement guide, add a `[histories.<slug>]` section to [the site configuration](../src/ormos/config.toml). This section also supplies the introduction, guide link and optional search hint. Only pages with a `history` block enter the automatic comparisons.

Wrap the original content in `<div id="transcript">` and put archive notes and sources outside it. The builder compares paragraphs and rows between adjacent captures. Keep repeated rows and give mana images their symbols as alt text. Link announcements from the guide when the complete list is missing.

### Treasure Chests

Wizards of the Coast and MTGO.com revised the same page as prizes changed. The [Treasure Chests column](https://archive.ormos.uk/columns/treasure-chests) keeps a separate article for each distinct version. Use the printed “Last Updated” date for `published`. Keep the effective date and the capture times separate. If two versions share a date, keep both articles and link their comparisons.

The [announcement guide](../content/en/articles/treasure-chests/undated/announcements.md) links to full articles and includes excerpts where Ormos lacks the full text. It has no publication date.

### Table search

The builder indexes table rows directly from the articles in all three histories. Give each row an ID such as `b3-1` (block 3, row 1). Use `b3-header` for a heading row. The first data row is `b3-1` with headings or `b3-0` without them. In announcements, prefix each ID with the publication date, for example `news-2018-04-11-b3-1`.

## Media links

`data/media-urls.jsonl` records public destinations for historical image and media URLs. Each line contains `original_url`, `target_url`, and `kind`. An original URL can have several entries when the archive holds different versions.

When a Wizards or Wayback link maps to one file on `media.ormos.uk`, use the full Ormos URL in the Markdown. Keep the link text and any fragment, such as `#page=4`. Use the same URL in clickable menus. Keep the original URLs in the media map and source citations. Leave the link in place if the map has no Ormos copy or several possible destinations.

For a downloadable image such as a desktop wallpaper, use `kind: image` and add `"download": true`. Link to the full image on `i.ormos.uk` only when the map gives one download URL.

For an inline image or thumbnail on `media.wizards.com`, [look up the image itself](building.md#find-an-ormos-copy-of-a-wizards-file). If it matches a single Ormos file, use that file's URL in Markdown. Record the original URL in the media map with `kind: image`. A thumbnail and the full image it links to can be different files.

When you add a working destination, remove its original URL from `data/missing-media.jsonl`. Update any links to the file in the same change, including links in illustrated menus.

CI runs `ormos-build` with `--require-direct-downloads`. If a link still needs a direct Ormos URL, the build stops and prints the page, the original URL and the replacement. This also applies when only the media map or podcast aliases change. A normal local build still resolves historical links.

To check the missing media list in a full checkout, run the same command as CI.

```sh
uv run --locked python -m ormos.check_paths --media-report ../media-review.csv
```

The command reads links in articles, set pages and minisites. It reports duplicate entries, addresses that no page links to and files on the missing list that already have a destination.

CI requires a record in the media map or the missing list for each file that a reader can click on `media.wizards.com`. This includes full-size images, e-books and files without an extension. It excludes links to articles and indexes, and images that appear only inside a page. If a thumbnail links to a wallpaper, record the wallpaper.

On other Wizards hosts, CI requires a record for PDFs, ZIPs and the audio and video formats from the original import (`.avi`, `.m4a`, `.m4v`, `.mov`, `.mp3`, `.mp4`, `.mpeg`, `.webm` and `.wmv`). The builder also recognizes podcast aliases.

For a Wayback link, record the Wizards URL inside it. Keep the query string and omit the fragment.

Open the file before you decide where to record it. A Wayback capture can return HTTP 200 for an incomplete ZIP. CI uses the local records and makes no network requests.

The `media-review` artifact lists other downloads that still need review, such as Word documents and deck files on `www.wizards.com`. Each row gives the original URL, an example link and the Markdown file that contains it. These links do not block a build.

To embed an audio clip, use an `<audio>` element with `controls preload="metadata"` and an `aria-label` that describes the clip. Point `src` at the file on `media.ormos.uk`. See the [Drive to Work sample](../content/en/articles/feature/2015/04-01-announcing-drive-to-work-the-box-set.md).

For videos, link to the original MP4 on `media.ormos.uk`. In `data/videos.json`, list each referring article ID in `article_ids`. The builder links those articles to the video page. Explicit downloads and links to a playback time still open the file. If a browser needs a converted copy, put its address in `playback_url` and keep the original MP4 in `url`.

Add a matching record to `data/video-transcripts.json` for each video. Use `transcribed` for timed captions and searchable text, `no_speech` for clips without dialogue, and `unavailable` when the speech is unclear. For clips without captions, set both checksums to `null`. If you cannot identify the language, set `locale` to `null`.

## Gatherer links

Keep the original links and labels in Markdown. For a link to a specific printing or a set search, record the original Gatherer URL without the Wayback prefix and the verified destination in `data/gatherer-links.jsonl`. Match the Multiverse ID for a printing. For a search, make sure Gatherer returns the requested cards and applies every filter. If it cannot, use the matching archived download or a Scryfall search.

For a Gatherer `Image.ashx` URL, match the scan to the printing shown on the page. The image and its link can refer to different printings. Upload the scan to `i.ormos.uk` and record both its source and the Gatherer image URL in `data/media-urls.jsonl`. On the Gatherer row, set `inline_on` to the list of page paths that use this scan. If a set page reuses an article, use the article path.

## Add a story page

The builder lists each story directory under `/minisites`. Register a new directory under `story_directories` in [config.toml](../src/ormos/config.toml). Use its public path as the key and the text of the return link as the value. Put the directory and its children in `content/story/`, for example `multiverse.md` and `multiverse/faq.md`.

Use `kind: story` and omit the article column. Put plane profiles in `content/story/planes/` and Planeswalker profiles in `content/story/planeswalkers/`. Set `image` to the portrait on `i.ormos.uk`. Link each new profile from [Planes](../content/story/planes.md) or [Planeswalkers](../content/story/planeswalkers.md).

Keep the original capture details and list other verified Wizards addresses under `source_aliases`. Include the full query string for addresses such as `default.asp?x=magic/products/storylineFAQ`. The builder recognizes Drupal nodes with or without the English prefix.

If a profile changed, keep each distinct text under a dated “Other versions” entry. Record its source under `supplemental_sources`. The builder preserves a citation that matches the exact `wayback_url` there. Other links to the same profile open its Ormos page. See [Karn](../content/story/planeswalkers/karn.md).

If you move a page, keep its ID and replace its old path in the search plan. Update the Wizards URL map, redirect the old path and point the permanent link at the new path.

## Add an article from *The Duelist*

Keep each article in its own [column](../content/en/articles/duelist-the-drafting-table/1998/21-all-the-right-tools.md). Use the magazine's column name with the prefix `The Duelist: `. Put one-off articles in `The Duelist: Features`.

Use the cover year for the directory and the `published` field. Set `duelist_issue` to the issue number and add `duelist_page` if the contents give a page number. The archive uses these fields to list the article under its issue, author, column and year.

For a web feature, set `duelist_online: true` and omit `duelist_page`. The article appears under **Online features** on its issue page. Compare the text before linking it to an entry in the printed contents. For example, [issue 35](https://archive.org/details/the-duelist-35/page/n41/mode/1up) printed Eric Tam’s “Rage Against the Machine”. Wizards filed his follow-up, [“Kickstarting Your Brain”](../content/en/articles/duelist-the-drafting-table/1999/35-kickstarting-your-brain.md), under the same issue online.

The [back issues](../sites/the-duelist/) use the dates and contents from Wizards' site. Link the title in the issue's Markdown file to the article. Leave an entry as plain text if the article is unavailable. Keep the original URL in `source` and record other Wizards addresses for the same page in `source_aliases` on articles or `aliases` on issues.

The [Interactive Encyclopedia](https://encyclopedia.ormos.uk/library/) sometimes includes a different edition of the same article. Compare the texts before you set `encyclopedia_slug` to the directory name under `/library/`. For example, the CD chapter [Reanimator Decks](https://encyclopedia.ormos.uk/library/reanimator-decks/) includes the original [Bring Out Your Dead](../content/en/articles/duelist-deck-deconstruction/1997/20-bring-out-your-dead.md) followed by updated decklists.

## Add a set

Save each release in `sets/<slug>/index.md`. The builder lists it once at `/sets` and publishes the main page at `/sets/<slug>`.
Use [Future Sight](../sets/future-sight/index.md) as an example. Include the title, release date, category and set code.

Set `released` to the date the product went on sale, for example `released: '2007-05-04'`. For grouped products, use the first release. For digital-only sets, use the online release. If only the month is certain, use `YYYY-MM`. The directory lists the newest sets first. The left arrow goes to the previous release and the right arrow goes to the next. Sets with the same date appear in alphabetical order.

Host set images on `i.ormos.uk` and use their full URLs in the Markdown and page headers. Set `art` to the original artwork and `thumb` to the directory thumbnail when available. The directory uses `art` if you omit `thumb`.

Put the product page in `index.md`. For a separate launch site, use `minisite/index.md` and put its other pages in the same directory. Use `book.md` for a novel’s product page and `primer.md` for a rules primer. Give each page a label. Record the original URL, capture date, capture link and source hash under `source`. Use `aliases` for other Wizards URLs that led to the same page. If Wizards reused a URL across releases, set `dated_only: true` under `source` and include the dated `wayback_url`. This keeps links without a date from pointing to the wrong release.

If the Card Set Archive article exists in `content/`, set `archive` to its public path. The builder uses the article as the main page if there is no product page. Otherwise it adds the article at `/sets/<slug>/archive`. Keep the original article in its column. Save a separately restored archive page as `archive.md` only if there is no article.

Search includes each set page and standalone minisite by title and full text. For a page that reuses an article through `archive`, replace the article path in `data/search-plan.json` with the set page path in the same position. If you restore a separate capture of the same article, set `search_article` to its article path and use the same rule. Both pages stay available. The set page takes the article’s place in search and keeps its publication date, filters and any exclusion.

When you combine several captures into one page, add a `sections` entry for each continuation. Use its HTML ID as the key and record its capture details as you do for `source`. Links to the old page then open the matching section. See the [Mercadian Masques novel guide](../sets/mercadian-masques/minisite/novel-guide.md).

For an illustrated menu, record the image dimensions and clickable areas under `layout`. Use the hosted image URLs for `src` in `images` and for any `hover` images in `areas`. Repeat the links as Markdown below the header so readers can use the site without the images. Keep works that stand alone in `sites/`.

Link to the Flash player at `/flash/<sha256>` from any page that uses it. The player lists the pages that link to it, including illustrated menus. A link and an embedded player on the same page produce one return link.

Follow the [media link instructions](#media-links) for text card lists, translated rules primers and sample chapters. Before you add a copy to the media map, make sure that its bytes match the archived file and that the file opens in the expected format.

## Restore a crossword

Follow the [Lorwyn crossword](../content/en/articles/arcana/2007/09-19-lorwyn-preview-crossword.md) for an article or the [Future Sight crossword](../sets/future-sight/minisite/xword.md) for a minisite. Inside `<section class="crossword">`, indent each row of the square grid by four spaces. Use `.` for a letter and `#` for a black square. List the numbered clues under `## Across` and then `## Down`. The builder numbers the squares and matches them to the clues.

If you can confirm the full solution, replace every dot with an uppercase letter and record the source. The builder includes the answer key in the page source. When readers select Check answers, the puzzle marks incorrect letters and skips empty squares. If the solution is incomplete, leave all the dots in place. Readers can still play.

If the puzzle offered a reward, put it in a `<details>` block after the last clue, inside the section. The [Morningtide crossword](../sets/morningtide/minisite/xword.md) reveals a preview card after a correct solution.

## Restore an acrostic

Use the [Morningtide acrostic](../sets/morningtide/minisite/acrostic.md) as a guide. Put the grid inside `<section class="acrostic">`. Use the same letters and blocks as for a crossword. Each row must have the same width.

Under `## Clues`, start each clue with a letter in order from `**A.**`. End the paragraph with the square numbers in answer order, in backticks. Count the white squares from 1 across each row from top to bottom. Use each number exactly once. The builder uses the numbers to connect the answers to the grid.

## Add a standalone page

Save the page as `sites/<slug>.md`.
Start the first line with `# ` and the page title.
The archive builder publishes the page at `/<slug>` with the shared archive layout and adds it to the sitemap.

For a minisite with several pages, put the menu in `sites/<slug>.md` and each feature in `sites/<slug>/<feature>.md`. Only the menu appears in the Minisites directory. Link to each feature at `/<slug>/<feature>` and add its path to the search plan.

For a section within a minisite, put `index.md` in the section folder. For example, [the author directory](../sites/books/bio/index.md) appears at `/books/bio` and shares the Books stylesheet. Add `/books/bio` to the search plan. Only Books appears in the Minisites directory.

To put a minisite inside another section, give the menu and its directory the same name. For example, [Encyclopedia Dominia](../sites/the-duelist/encyclopedia-dominia.md) has its own directory at `sites/the-duelist/encyclopedia-dominia/`. Its menu appears at `/the-duelist/encyclopedia-dominia`.

To embed a video, use a `<video>` element with `controls playsinline preload="metadata"` and an `aria-label`. Point `src` at the MP4 on `media.ormos.uk`. See the [Odyssey trailer](../sites/magic-odyssey/trailer-hi.md).

For styles that apply only to this minisite, save a stylesheet in `sites/<slug>.css`. The menu and its feature pages share it.

For interactive features, put `<feature>.js` next to `<feature>.md`. The builder loads the module on that page. Put the menu script in `<slug>/index.js`. You can import shared modules from the same directory with relative paths.

To support lookup by the original URL, add `sources.jsonl` in the feature directory. Use one row per capture with the original `url`, the `wayback_url` and the Ormos `path`. The path can include a fragment such as `#note-1`. Keep the SHA-256 of the original file in `sha256`.

## Find a page by its old URL

Paste the original article, event or set URL on the [lookup page](https://archive.ormos.uk/lookup). The lookup opens a matching permalink. If several pages match, it prefers English.

To share a lookup, use `/lookup?url=<encoded-url>` or `/lookup?hash=<sha1>`. Compute the SHA-1 hash from the exact URL in UTF-8.

The builder expands `data/wizards-urls.csv.gz` to `/wizards-urls.csv` and uses it to build the lookup. It also reads source URLs in document headers.
