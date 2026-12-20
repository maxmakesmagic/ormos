# Editing the archive

The archive stores article and event pages as Markdown files in [`content/`](../content/). Each file starts with a YAML header. [Build the site locally](building.md) to preview changes.

## Markdown file locations

From the root of a full checkout, run `uv run --locked python -m ormos.check_paths`. The command reads every Markdown file under `content/` and reports files whose locations disagree with their YAML headers. The archive build on GitHub runs the same command.

The file for an article with `path: /en/articles/wallpapers/2003/08-29-ancient-tomb` belongs at `content/en/articles/wallpapers/2003/08-29-ancient-tomb.md`. Use the language, `column_slug` and publication year for the directories. Use `undated` if the publication date is unknown.

When you move a file, update its `path`, internal links, Wizards URL mappings and search plan. Redirect the old URL in `data/redirects.jsonl` and update any earlier redirects to point directly to the new URL. Keep the article ID.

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

## Flash players

Flash uses the pinned Ruffle package installed by `npm ci`. The Flash catalog in `data/flash.json` records the SHA-256 hashes for movies on `media.ormos.uk` and puzzle images on `i.ormos.uk`.
To place a Flash player in an article, add `![Animation name](/flash/<catalog-id>)` as a separate paragraph.
Add a `poster_url` to the catalog entry if readers open the embedded player from a preview image.

## Card images

Use a `card-frame` figure in Markdown to add a frame around a card image.
Keep an original card link around the image when available. Add a `figcaption` if the archive records a caption.

```html
<figure class="card-frame">
  <img src="https://i.ormos.uk/..." alt="Card name">
</figure>
```

## Search index

To keep a page out of title and full-text searches, give the reason in its YAML header.

```yaml
search_exclusion: The archive has no cards for this week's sealed pool.
```

The reason must be nonempty text. It stays in the source. Readers can still browse to the page or open its URL. Keep its path in `data/search-plan.json`.

For Sealed Deck Builder articles, remove `search_exclusion` from each copy of the exercise when you restore even a partial pool in `data/sealed-decks.json`.

The search plan records the order of pages within each shard. Keep that order when you edit `data/search-plan.json` because Pagefind uses it to assign page numbers.
When you add a canonical page, append its path to a shard or add a shard for it.

## Treasure Chests

Wizards of the Coast and MTGO.com revised the same page as prizes changed. The [Treasure Chests column](https://archive.ormos.uk/columns/treasure-chests) keeps a separate article for each distinct version. Use the printed “Last Updated” date for `published`. Keep the effective date and the capture times separate. If two versions share a date, keep both articles and link their comparisons.

The [announcement guide](../content/en/articles/treasure-chests/undated/announcements.md) links to full articles and includes excerpts where Ormos lacks the full text. It has no publication date.

The builder indexes table rows directly from the articles. Give each row an ID such as `b3-1` (block 3, row 1). Use `b3-header` for a heading row. The first data row is `b3-1` with headings or `b3-0` without them. In announcements, prefix each ID with the publication date, for example `news-2018-04-11-b3-1`.

## Media links

`data/media-urls.jsonl` records public destinations for historical image and media URLs. Each line contains `original_url`, `target_url`, and `kind`. An original URL can have several entries when the archive holds different versions.

The builder uses the media map to repair historical links and prefers Ormos copies to verified Wizards or Wayback destinations. When you add a working destination, remove its original URL from `data/missing-media.jsonl`.

## Add a standalone page

Save the page as `sites/<slug>.md`.
Start the first line with `# ` and the page title.
The archive builder publishes the page at `/<slug>` with the shared archive layout and adds it to the sitemap.

## Find a page by its old URL

Paste the original article or event URL on the [lookup page](https://archive.ormos.uk/lookup). The lookup opens a matching permalink. If several pages match, it prefers English.

To share a lookup, use `/lookup?url=<encoded-url>` or `/lookup?hash=<sha1>`. Compute the SHA-1 hash from the exact URL in UTF-8.

The builder expands `data/wizards-urls.csv.gz` to `/wizards-urls.csv` and uses it to build the lookup. It also reads source URLs in document headers.
