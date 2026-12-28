import assert from "node:assert/strict";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { restorePages, savePages } from "./cache.mjs";

test("save only rebuilt groups and look up earlier records from the same group", async t => {
  const root = mkdtempSync(join(tmpdir(), "pagefind-test-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  process.env.PAGEFIND_CACHE_VERSION = "binary";
  process.env.GITHUB_SHA = "commit";
  const pages = join(root, "pages");
  const group = join(pages, "part-001");
  const saved = [];
  const client = {
    async saveCache(paths, key) { saved.push({ paths, key }); },
    async restoreCache(paths, key, fallback) {
      assert.deepEqual({ paths, key }, saved[0]);
      assert.deepEqual(fallback, ["pagefind-pages-binary-part-001-"]);
    },
  };
  await savePages(pages, client);
  assert.deepEqual(saved, []);
  mkdirSync(group, { recursive: true });
  writeFileSync(join(root, "part-002.zip"), "");
  await savePages(pages, client);
  assert.deepEqual(saved, [{ paths: [group], key: "pagefind-pages-binary-part-001-commit" }]);
  await restorePages(group, client);
});
