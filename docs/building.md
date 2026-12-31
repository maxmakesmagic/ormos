# Build Ormos locally

The builder reads the Markdown files in `content/` and writes a static website. It reads redirects, Wizards URL mappings, the search plan and video transcripts from `data/`. The checkout includes these files.

## Build and preview the site

Install uv, Node.js, and npm. The archive uses npm to install Ruffle for Flash content. Public searches use the [SQLite index on Azure](deployment.md#publish-the-sqlite-search-index).

Run these commands from the checkout.

```sh
npm ci --ignore-scripts
uv run --locked ormos-build --output ../ormos-site
uv run --locked python -m http.server 8000 --directory ../ormos-site
```

Open [the local site](http://localhost:8000/). For each new build, choose a fresh output directory and use the same directory in the server command.

The local site supports author and column suggestions. The search API accepts browser requests from `https://archive.ormos.uk` only. To try a full search, use the [public search page](https://archive.ormos.uk/search).

## Reuse rendered pages

Pass `--html-cache <directory>` to save the HTML and metadata for each Markdown document. Keep the cache outside the site and use a fresh output directory for each build.

```sh
uv run --locked ormos-build --output ../ormos-next --html-cache ../ormos-html
```

Ormos uses Git’s file IDs for tracked documents that match the index. It reads the contents of edited and untracked files. The same command works outside a Git checkout.

Changes to the renderer, templates or shared link maps invalidate all saved pages. Changes to an article’s inline images, videos or sealed pool affect only that article. Ormos rebuilds missing or damaged entries and always regenerates history links, navigation and redirects.

Pull requests can read the cache from `main`. Only successful builds on `main` save it. The build log lists how many pages Ormos restored and how long it spent restoring and rendering pages.

## Build the search index locally

The builder makes sure each canonical page appears once in `data/search-plan.json`, even if the page is excluded from search. The browser uses `/assets/search-suggestions.json` for local suggestions.

To build the same SQLite files as the deployment workflow, use a new output directory for each step. Keep the search input and the index outside the site directory.

```sh
uv run --locked ormos-build --output ../ormos-site --search-input ../search.msgpack
uv run --locked --group snapshot python -m ormos.sqlite_search ../ormos-site ../search.msgpack ../search-index
```

For changes to the archive, see [Editing the archive](editing.md). To compare a build with the deployed site, see [Deployment](deployment.md).

## Find an Ormos copy of a Wizards file

Run this from the checkout. A lookup needs no R2 credentials.

```sh
uv run --locked ormos-media-index lookup https://media.wizards.com/2014/images/daily/li20141126_PTQ-Sealed-Deck.jpg
```

The command sends an HTTPS `HEAD` request and reads no file contents. For a Wayback link, it asks Wizards about the original URL. The result describes the file Wizards serves today.

The command compares the byte count and the MD5 part of the ETag against both Ormos inventories. It prints every matching URL, one per line. An ETag can also be opaque or describe a multipart upload. Treat matches as candidates and keep any download or link edits separate.

### Look up an archived file

If you have a Wayback CDX record for a successful capture, pass its `digest` to `--cdx`. This example finds the Apocalypse sample chapter.

```sh
uv run --locked ormos-media-index lookup --cdx 3KOFSASDHMF2H74TKOD5NFJDH3JFRI5H
```

This lookup works offline. It prints all nonempty Ormos files with that digest, even if the original file moved or changed. Use the digest for the capture you want. The same URL can refer to different files over time.

### Look up a batch of URLs

For a batch, supply one URL per line or a CSV file with an `original_url` column.

```sh
uv run --locked ormos-media-index lookup --input urls.txt --output matches.csv
```

The CSV lists the original URL, response headers and time of the request in UTC. It contains one row per match. Without `--output`, the command writes the CSV to standard output.

| Result | Meaning |
| --- | --- |
| `match` | The size and MD5 match an Ormos file. |
| `no_match` | No entry in the current inventories matches. |
| `inconclusive` | The headers or a multipart ETag prevent a comparison. |
| `unavailable` | Wizards returned 404 or 410. |
| `error` | The URL or request failed. |

The command caches successful responses for 24 hours in `$XDG_CACHE_HOME/ormos/media-index.sqlite3` or `~/.cache/ormos/media-index.sqlite3`. Each lookup uses the current Ormos inventories. Rerun an interrupted batch to rebuild the CSV and reuse cached headers. Add `--refresh` to `lookup` to request fresh headers. You can delete the cache at any time.

### Refresh the Ormos inventories

Each entry requires the object key, byte count, ETag and `cdx`. The `cdx` field holds the SHA-1 of the file bytes in uppercase Base32, as in a Wayback CDX record.

After a change to either bucket, set `ORMOS_R2_ACCOUNT_ID` and `ORMOS_R2_LIST_TOKEN`. The token needs read access to `ormosimages` and `ormosmedia`. Start with the files in Git. A refresh from an empty directory downloads every object.

```sh
uv run --locked ormos-media-index refresh
uv run --locked ormos-media-index check --media-map data/media-urls.jsonl
```

If you use R2 S3 credentials, set the account ID, `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` and run `uv run --locked --group deploy ormos-media-index refresh`.

R2 does not supply the CDX digest. A refresh keeps it when the key, byte count and ETag all stay the same. For new or changed files, the command reads the bytes from the public Ormos URL and computes the digest. It compares the file size with the listing, the SHA-256 with the filename and the MD5 with any single-part ETag. If a read fails or a value differs, the command leaves both inventories intact.

Commit the changes to `data/media-index/images.jsonl` and `data/media-index/media.jsonl`. CI runs the same offline check on both files. It checks the required fields and key order and makes sure that each Ormos target in the media map has a nonempty inventory entry.

## Audit the media bucket

The `ormos-media-audit` command compares the files in `ormosmedia` with either the URL map or a complete site build. It skips images and the host’s `robots.txt`. Both reports are read-only.

If you use rclone, replace `remote` with the name of your R2 remote. You can reuse the inventory until the bucket changes. If any files lack extensions, remove `--no-mimetype` so rclone also reads the content types.

```sh
rclone lsjson remote:ormosmedia --recursive --files-only --fast-list --no-modtime --no-mimetype > media.json
uv run --locked ormos-media-audit --inventory media.json --unmapped > unmapped.csv
uv run --locked ormos-media-audit --inventory media.json --site ../ormos-site > unlinked.csv
```

To list the bucket directly, set `ORMOS_R2_ACCOUNT_ID` and `ORMOS_R2_LIST_TOKEN` with read access to `ormosmedia`. Omit `--inventory media.json` from the audit commands.

The first report lists files that lack a `target_url` in `data/media-urls.jsonl`. For a playback copy or a caption file, the map records the parent audio or video URL in `original_url` and sets `role` to `playback` or `captions`. These rows preserve the link to the original download.

The second report lists files that no page in the build links to. It counts downloads, player sources, captions and Flash embeds. A URL in the map alone does not count as a link. The CSV includes the URL, extension, size in bytes and any known source URLs for each file. Other sites can still link to these files.
