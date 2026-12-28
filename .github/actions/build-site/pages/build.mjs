// Use a JavaScript action so the cache client runs in the runner's action context.
import { execFileSync } from "node:child_process";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { savePages } from "./cache.mjs";

const root = process.env.RUNNER_TEMP;
const cache = join(root, "pagefind-cache");
execFileSync("uv", [
  "run", "--locked", "--no-sync", "ormos-build", "--require-direct-downloads",
  "--output", join(root, "site"), "--pagefind-cache", cache,
], {
  stdio: "inherit",
  env: {
    ...process.env,
    ORMOS_PAGEFIND_RESTORE: fileURLToPath(new URL("./restore.mjs", import.meta.url)),
  },
});

if (process.env.GITHUB_EVENT_NAME === "push" && process.env.GITHUB_REF === "refs/heads/main") {
  await savePages(join(cache, "pages"));
}
