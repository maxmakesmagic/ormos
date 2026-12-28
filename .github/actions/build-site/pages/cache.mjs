import { existsSync, readdirSync } from "node:fs";
import { basename, join } from "node:path";
import * as cache from "@actions/cache";

// An older copy of this shard can still contain useful records. Pagefind
// compares each record with the current page before it uses it.
function prefix(directory) {
  return `pagefind-pages-${process.env.PAGEFIND_CACHE_VERSION}-${basename(directory)}-`;
}

export async function restorePages(directory, client = cache) {
  const base = prefix(directory);
  const hit = await client.restoreCache([directory], base + process.env.GITHUB_SHA, [base]);
  console.log(`Page records for ${basename(directory)}: ${hit ?? "cache miss"}`);
}

export async function savePages(root, client = cache) {
  // A finished ZIP hit leaves no page directory on the runner.
  if (!existsSync(root)) return;
  const groups = readdirSync(root, { withFileTypes: true })
    .filter(entry => entry.isDirectory() && /^part-\d+$/.test(entry.name))
    .map(entry => join(root, entry.name));
  // Limit the number of archives compressed and uploaded at once.
  for (let i = 0; i < groups.length; i += 2) {
    await Promise.all(groups.slice(i, i + 2).map(async directory => {
      try {
        await client.saveCache([directory], prefix(directory) + process.env.GITHUB_SHA);
      } catch (error) {
        console.warn(`Could not save page records for ${basename(directory)}: ${error.message}`);
      }
    }));
  }
}
