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
