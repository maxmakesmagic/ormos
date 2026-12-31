# Deployment

## Plan an upload

Compare a [local build](building.md) with the inventory from the last verified deployment.

```sh
uv run --locked ormos-upload-plan --site ../ormos-site --baseline deployed.ndjson --output ../ormos-upload-plan
```

If the deployment received later updates, pass each verified inventory with `--overlay` in deployment order.

The plan writes new and changed files to `upload.ndjson`. It lists keys absent from the build in `removed.ndjson`.
If the deployment matches `inventory.ndjson`, use that file as the next baseline.

## Reuse the build inventory

The builder can save a local inventory alongside the site. It records the size and SHA-256 of the final HTML and copied assets. It reads any remaining files from disk. Keep the inventory outside the site so it never becomes a public file.

```sh
uv run --locked ormos-build --output ../ormos-site --inventory ../inventory.ndjson
```

With the deployment dependencies and read credentials for the state bucket, you can preview the changes.

```sh
uv run --locked --group deploy ormos-deploy --inventory ../inventory.ndjson --output ../ormos-upload-plan
```

The preview reads `deployment.zip` once and makes no requests to the site bucket. To compare the inventory with a full scan locally, run these commands.

```sh
uv run --locked ormos-inventory --site ../ormos-site --output ../scanned.ndjson
cmp ../inventory.ndjson ../scanned.ndjson
```

## GitHub deployment

Pushes to `main` build the site in the `production` environment. If `main` moves during the build, the workflow skips deployment and lists both commits in the job summary.

The production job passes both `--site` and `--inventory` from the same build to `ormos-deploy --apply`. It checks the local filenames, sizes, modification times, redirects and serving metadata before it writes to R2. If you edit the site after the build, omit `--inventory` to force a full scan.

The deploy verifies the bytes of each new or changed file before upload. It then deletes files in the deployment inventory that the new build omits. If the inventories match and no deployment is pending, the job makes no writes to R2.

Pull requests run lint and tests. Changes to archive content, data, source code, build scripts, or dependencies also trigger a site build. The site build can also calculate a dry upload plan for pull requests from branches in this repository.
When a pull request changes the inventory code, CI compares the generated inventory with a full local scan. Both files must match byte for byte.

## Publish the SQLite search index

The search bar submits the query to the archive’s search page. That page sends the query, filters and sort order to `https://search.ormos.uk/v1/search`. The Azure Function reads the private SQLite index. As you type, the browser looks up authors and columns in `/assets/search-suggestions.json` on the archive.

After a successful site deployment, the workflow builds compressed SQLite files from the rendered pages and transcripts. The builder passes page metadata and transcripts to the indexer in `search.msgpack`. The indexer skips pages with a `search_exclusion` reason. The files stay outside the public site.

The indexer uses a C++17 compiler (`c++`) to build `body-letters.pack`. This file maps sequences of four and five ASCII letters to document IDs. It preserves case so the search service can skip more documents before it reads the original text. The existing trigram index still handles short and complex patterns.

The deploy job signs in to Azure with the GitHub `production` environment. Restrict that environment to `main`. Configure the app registration to trust `https://token.actions.githubusercontent.com` for the subject `repo:maxmakesmagic/ormos:environment:production` and the audience `api://AzureADTokenExchange`. Grant the app's service principal `Storage Blob Data Contributor` on the private search container. Set these environment variables in GitHub.

| Variable | Value |
| --- | --- |
| `AZURE_CLIENT_ID` | Application ID of the publisher |
| `AZURE_TENANT_ID` | Directory ID |
| `AZURE_SUBSCRIPTION_ID` | Subscription that holds the storage account |
| `ORMOS_SEARCH_STORAGE_ACCOUNT` | Storage account name |
| `ORMOS_SEARCH_CONTAINER` | Private container name |

The publisher reuses identical files by SHA-256. It updates `current.json` only after all files are available. Readers use `current.files` to look up the blob names from one copy of the manifest. The publisher keeps the previous distinct snapshot and removes older index files.

If an upload fails, the previous index stays available. Rerun the deployment for the latest commit on `main`. A rerun can reuse files from the interrupted upload.

## Set up Cloudflare R2 and GitHub Actions

1. Create a private R2 bucket for deployment state. Upload `deployment.zip` to its root. The ZIP must contain `inventory.ndjson` from the last verified deployment.
2. Set the repository variables `ORMOS_R2_ACCOUNT_ID` and `ORMOS_R2_STATE_BUCKET`. Set `ORMOS_R2_SITE_BUCKET` if the site bucket name differs from `ormos-site`.
3. Create an R2 Object Read token for the state bucket only. Store the key pair as the repository secrets `R2_STATE_READ_ACCESS_KEY_ID` and `R2_STATE_READ_SECRET_ACCESS_KEY`.
4. Create the `production` environment. Restrict its deployment branches to `main`. Create an R2 Object Read & Write token for the site and state buckets. Store the key pair as the environment secrets `R2_DEPLOY_ACCESS_KEY_ID` and `R2_DEPLOY_SECRET_ACCESS_KEY`.

To batch metadata checks, add the optional `R2_LIST_API_TOKEN` secret to `production`. Use a Cloudflare R2 Admin Read only bearer token. This token grants read access across the account's R2 buckets. Keep the bucket-scoped S3 key pair for deploy writes.

The deployer uses R2 metadata listings for plans with at least 10,000 uploads or at least 1,000 removals in a single top-level directory. It uses S3 HEAD for missing or mismatched rows and when the token is absent.

For large removals, the deployer compares each batch with the inventory and deletes only keys in the plan. It then lists the directory through S3 to make sure every deleted key is gone. An incomplete verification stops the deployment before it commits the inventory.

To pack a verified inventory for the first deployment, run this command from the checkout.

```sh
uv run --locked python -m zipfile -c ../ormos-upload-plan/deployment.zip ../ormos-upload-plan/inventory.ndjson
```

## Deployment limits and recovery

The deploy command defaults to 32 concurrent requests. Use `--workers` to change the default. The production workflow sets `--upload-workers 256` for uploads and their inline checks. Separate verification and recovery steps keep the default. The deployment log reports the upload rate so you can compare runs.

If an R2 listing stops, the warning gives the page number, the number of objects read across the bucket (`scanned`), and the number of requested keys still missing (`unseen_keys`). The deploy also uses S3 HEAD for objects whose metadata differs, so the HEAD count can exceed `unseen_keys`.

For a failed PUT, use the request ID and `cf-ray` to trace the request. To find the affected site file in the run's `upload.ndjson`, compare `key_sha256` with the SHA-256 of each `key` encoded as UTF-8 without a trailing newline. The plan's `sha256` field hashes the file contents.

If a deployment stops partway through, dry runs use the last completed inventory. The next production run checks pending uploads and deletions before it plans new changes. If you update site objects directly in R2, do it between deployments. Refresh the deployment inventory before the next run.

The default Ubuntu runner clears unused toolchains before checkout. If it lacks enough free disk, set `ORMOS_RUNNER` to a GitHub-hosted Linux runner label with at least 40 GiB free. Fork builds use `ubuntu-24.04`.
