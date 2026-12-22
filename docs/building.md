# Build Ormos locally

The builder reads the Markdown files in `content/` and writes a static website. It reads redirects, Wizards URL mappings, the list of search shards and video transcripts from `data/`. The checkout includes these files.

## Build and preview the site

Install uv, Node.js, and npm. The builder uses Pagefind to create the search index.

Run these commands from the checkout.

```sh
npm ci --ignore-scripts
uv run --locked ormos-build --output ../ormos-site
uv run --locked python -m http.server 8000 --directory ../ormos-site
```

Open [the local site](http://localhost:8000/). For each new build, choose a fresh output directory and use the same directory in the server command.

## Reuse the search index

To reuse full-text Pagefind shards across local builds, pass `--pagefind-cache <directory>`. The builder reads the cache when the page order, HTML bytes, and indexing settings match.

For changes to the archive, see [Editing the archive](editing.md). To compare a build with the deployed site, see [Deployment](deployment.md).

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
