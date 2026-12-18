#!/usr/bin/env bash
set -euo pipefail

if [[ ${GITHUB_REF:?} != refs/heads/main ]]; then
    printf 'Deployment requires the main branch.\n' >&2
    exit 1
fi

current_sha=$(gh api "repos/${GITHUB_REPOSITORY:?}/git/ref/heads/main" --jq .object.sha)
if [[ ! $current_sha =~ ^[0-9a-f]{40}$ ]]; then
    printf 'GitHub did not return a valid commit SHA for main.\n' >&2
    exit 1
fi

if [[ ${GITHUB_SHA:?} == "$current_sha" ]]; then
    echo 'current=true' >> "$GITHUB_OUTPUT"
else
    echo 'current=false' >> "$GITHUB_OUTPUT"
    printf 'Skipped deployment of `%s` because `main` now points to `%s`.\n' \
        "$GITHUB_SHA" "$current_sha" | tee -a "$GITHUB_STEP_SUMMARY"
fi
