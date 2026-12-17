# Ormos

Ormos is an archive of Magic: The Gathering articles and events. The builder reads the Markdown in `content/` and writes a static website.

## Build locally

Install uv, Node.js, and npm. The builder uses Pagefind to create the search index.

Run these commands from the checkout.

```sh
npm ci --ignore-scripts
uv run --locked ormos-build --output ../ormos-site
uv run --locked python -m http.server 8000 --directory ../ormos-site
```

Open http://localhost:8000/. Choose a new output directory for each build.

To reuse full-text Pagefind shards across local builds, pass `--pagefind-cache <directory>`. The builder reads the cache when the page order, HTML bytes, and indexing settings match.

The builder reads redirects, Wizards URL mappings, the search shard list, and video transcripts from `data/`. The checkout contains these files.

List writers under `authors` and translators under `translated_by` in the article header. Both lists use `slug` and `name` to link to a person's profile. If the original credit differs from the profile name, add `byline` to that person's entry.

A profile lists translations separately from articles the person wrote. Each translation links to the original writer's profile. The author search filter only includes writers.

Use `published` for the actual publication date. Set `presentation_date` if the article uses a different date as part of its premise.

To group related article pages, list their canonical paths under `associated_pages` in the introduction's header. Author listings group the pages under the introduction.
To send readers to a random branch, add `data-random-branch` to the introduction's start link. Give the link an `href` to a starting branch so it also works without JavaScript.

Each line in `data/event-names.jsonl` records an event code, a display name, and the archive path that supports the name.
Use `Grand Prix <place> <year>` and `Pro Tour <name> <year>`. Put any edition qualifier before the year. Use the year when the event took place.

Flash uses the pinned Ruffle package installed by `npm ci`. The Flash catalog in `data/flash.json` records the SHA-256 hashes for movies on `media.ormos.uk` and puzzle images on `i.ormos.uk`.
To place a Flash player in an article, add `![Animation name](/flash/<catalog-id>)` as a separate paragraph.
Add a `poster_url` to the catalog entry if readers open the embedded player from a preview image.

Use a `card-frame` figure in Markdown to add a frame around a card image.
Keep an original card link around the image when available. Add a `figcaption` if the archive records a caption.

```html
<figure class="card-frame">
  <img src="https://i.ormos.uk/..." alt="Card name">
</figure>
```

The search plan records the order of pages within each shard. Keep that order when you edit `data/search-plan.json` because Pagefind uses it to assign page numbers.
When you add a canonical page, append its path to a shard or add a shard for it.

`data/media-urls.jsonl` records public destinations for historical image and media URLs. Each line contains `original_url`, `target_url`, and `kind`. An original URL can have several entries when the archive holds different versions.

The builder uses the media map to repair historical links and prefers Ormos copies to verified Wizards or Wayback destinations. When you add a working destination, remove its original URL from `data/missing-media.jsonl`.

## Add a standalone page

Save the page as `sites/<slug>.md`.
Start the first line with `# ` and the page title.
The archive builder publishes the page at `/<slug>` with the shared archive layout and adds it to the sitemap.

## Find a page by its old URL

Paste the original article or event URL at `/lookup`. The lookup opens a matching permalink. If several pages match, it prefers English.

To share a lookup, use `/lookup?url=<encoded-url>` or `/lookup?hash=<sha1>`. Compute the SHA-1 hash from the exact URL in UTF-8.

The builder expands `data/wizards-urls.csv.gz` to `/wizards-urls.csv` and uses it to build the lookup. It also reads source URLs in document headers.

## Plan an upload

Compare a completed build with the inventory from the last verified deployment.

```sh
uv run --locked ormos-upload-plan --site ../ormos-site --baseline deployed.ndjson --output ../ormos-upload-plan
```

If the deployment received later updates, pass each verified inventory with `--overlay` in deployment order.

The plan writes new and changed files to `upload.ndjson`. It lists keys absent from the build in `removed.ndjson`.
If the deployment matches `inventory.ndjson`, use that file as the next baseline.

## GitHub deployment

Pushes to `main` build and deploy the site in the `production` environment. The deploy uploads new and changed files first. It then deletes files in the deployment inventory that the new build omits.

Pull requests run lint and tests. Changes to archive content, data, source code, build scripts, or dependencies also trigger a site build. The site build can also calculate a dry upload plan for pull requests from branches in this repository.

1. Create a private R2 bucket for deployment state. Upload `deployment.zip` to its root. The ZIP must contain `inventory.ndjson` from the last verified deployment.
2. Set the repository variables `ORMOS_R2_ACCOUNT_ID` and `ORMOS_R2_STATE_BUCKET`. Set `ORMOS_R2_SITE_BUCKET` if the site bucket name differs from `ormos-site`.
3. Create an R2 Object Read token for the state bucket only. Store the key pair as the repository secrets `R2_STATE_READ_ACCESS_KEY_ID` and `R2_STATE_READ_SECRET_ACCESS_KEY`.
4. Create the `production` environment. Restrict its deployment branches to `main`. Create an R2 Object Read & Write token for the site and state buckets. Store the key pair as the environment secrets `R2_DEPLOY_ACCESS_KEY_ID` and `R2_DEPLOY_SECRET_ACCESS_KEY`.

To batch metadata checks before and after uploads, add the optional `R2_LIST_API_TOKEN` secret to `production`. Use a Cloudflare R2 Admin Read only bearer token. This token grants read access across the account's R2 buckets. The deploy uses batching for plans with at least 10,000 uploads. It uses S3 HEAD when the token is absent or the list cannot verify an object. Keep the bucket-scoped S3 key pair for deploy writes.

To pack a verified inventory for the first deployment, run this command from the checkout.

```sh
uv run --locked python -m zipfile -c ../ormos-upload-plan/deployment.zip ../ormos-upload-plan/inventory.ndjson
```

The deploy command runs up to 32 R2 requests at a time. Use `--workers` to set the concurrency when you run it locally.

If a deployment stops partway through, dry runs use the last completed inventory. The next production run checks pending uploads and deletions before it plans new changes. If you update site objects directly in R2, do it between deployments. Refresh the deployment inventory before the next run.

The default Ubuntu runner clears unused toolchains before checkout. If it lacks enough free disk, set `ORMOS_RUNNER` to a GitHub-hosted Linux runner label with at least 40 GiB free. Fork builds use `ubuntu-24.04`.
