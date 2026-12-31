// Use a JavaScript action so the cache client runs in the runner's action context.
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { savePages } from "./cache.mjs";

const root = process.env.RUNNER_TEMP;
const cache = join(root, "pagefind-cache");
const html = join(root, "html-cache");
const publish = process.env.GITHUB_EVENT_NAME === "push" && process.env.GITHUB_REF === "refs/heads/main";
execFileSync("uv", [
  "run", "--locked", "--no-sync", "ormos-build", "--require-direct-downloads",
  "--output", join(root, "site"), "--inventory", join(root, "inventory.ndjson"),
  "--pagefind-cache", cache,
  ...(publish ? ["--search-input", join(root, "search.msgpack")] : []),
  // A pull request with an empty cache has nowhere to save a first render.
  ...(publish || existsSync(html) ? ["--html-cache", html] : []),
], {
  stdio: "inherit",
  env: {
    ...process.env,
    ORMOS_PAGEFIND_RESTORE: fileURLToPath(new URL("./restore.mjs", import.meta.url)),
  },
});

if (publish) {
  await savePages(join(cache, "pages"));
}
