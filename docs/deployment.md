# Deployment

## Plan an upload

Compare a [local build](building.md) with the inventory from the last verified deployment.

```sh
uv run --locked ormos-upload-plan --site ../ormos-site --baseline deployed.ndjson --output ../ormos-upload-plan
```

If the deployment received later updates, pass each verified inventory with `--overlay` in deployment order.

The plan writes new and changed files to `upload.ndjson`. It lists keys absent from the build in `removed.ndjson`.
If the deployment matches `inventory.ndjson`, use that file as the next baseline.

## GitHub deployment

Pushes to `main` build the site in the `production` environment. If `main` moves during the build, the workflow skips deployment and lists both commits in the job summary.

The deploy uploads new and changed files first. It then deletes files in the deployment inventory that the new build omits.

Pull requests run lint and tests. Changes to archive content, data, source code, build scripts, or dependencies also trigger a site build. The site build can also calculate a dry upload plan for pull requests from branches in this repository.

## Set up Cloudflare R2 and GitHub Actions

1. Create a private R2 bucket for deployment state. Upload `deployment.zip` to its root. The ZIP must contain `inventory.ndjson` from the last verified deployment.
2. Set the repository variables `ORMOS_R2_ACCOUNT_ID` and `ORMOS_R2_STATE_BUCKET`. Set `ORMOS_R2_SITE_BUCKET` if the site bucket name differs from `ormos-site`.
3. Create an R2 Object Read token for the state bucket only. Store the key pair as the repository secrets `R2_STATE_READ_ACCESS_KEY_ID` and `R2_STATE_READ_SECRET_ACCESS_KEY`.
4. Create the `production` environment. Restrict its deployment branches to `main`. Create an R2 Object Read & Write token for the site and state buckets. Store the key pair as the environment secrets `R2_DEPLOY_ACCESS_KEY_ID` and `R2_DEPLOY_SECRET_ACCESS_KEY`.

To batch metadata checks before and after uploads, add the optional `R2_LIST_API_TOKEN` secret to `production`. Use a Cloudflare R2 Admin Read only bearer token. This token grants read access across the account's R2 buckets. The deploy uses batching for plans with at least 10,000 uploads. It uses S3 HEAD when the token is absent or the list cannot verify an object. Keep the bucket-scoped S3 key pair for deploy writes.

To pack a verified inventory for the first deployment, run this command from the checkout.

```sh
uv run --locked python -m zipfile -c ../ormos-upload-plan/deployment.zip ../ormos-upload-plan/inventory.ndjson
```

## Deployment limits and recovery

The deploy command runs up to 32 R2 requests at a time. Use `--workers` to set the concurrency when you run it locally.

If an R2 listing stops, the warning gives the page number, the number of objects read across the bucket (`scanned`), and the number of requested keys still missing (`unseen_keys`). The deploy also uses S3 HEAD for objects whose metadata differs, so the HEAD count can exceed `unseen_keys`.

For a failed PUT, use the request ID and `cf-ray` to trace the request. To find the affected site file in the run's `upload.ndjson`, compare `key_sha256` with the SHA-256 of each `key` encoded as UTF-8 without a trailing newline. The plan's `sha256` field hashes the file contents.

If a deployment stops partway through, dry runs use the last completed inventory. The next production run checks pending uploads and deletions before it plans new changes. If you update site objects directly in R2, do it between deployments. Refresh the deployment inventory before the next run.

The default Ubuntu runner clears unused toolchains before checkout. If it lacks enough free disk, set `ORMOS_RUNNER` to a GitHub-hosted Linux runner label with at least 40 GiB free. Fork builds use `ubuntu-24.04`.
