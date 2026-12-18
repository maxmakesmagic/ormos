"""Exercise the browser search pagination with controlled Pagefind responses."""

import shutil
import subprocess
from pathlib import Path

import pytest

_SEARCH_JS = Path(__file__).resolve().parents[1] / "src/ormos/assets/search.js"
_HARNESS = """
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

class Element {
  constructor(tagName) {
    this.tagName = tagName;
    this.children = [];
    this.listeners = {};
    this.textContent = "";
  }

  addEventListener(event, callback) { this.listeners[event] = callback; }
  append(...children) { this.children.push(...children); }
  replaceChildren(...children) { this.children = children; }
  after(...siblings) {
    let previous = this;
    for (const sibling of siblings) {
      sibling.nextElementSibling = previous.nextElementSibling;
      previous.nextElementSibling = sibling;
      previous = sibling;
    }
  }
  setAttribute(name, value) { this[name] = value; }
}

const form = new Element("form");
const input = new Element("input");
const scope = Object.assign(new Element("select"), { value: "article" });
const sort = Object.assign(new Element("select"), { value: "relevance" });
const status = new Element("p");
const results = new Element("ol");
form.elements = { namedItem: () => scope };
form.hasAttribute = () => false;

const controls = {
  "#search": form,
  "#query": input,
  "#search-language": Object.assign(new Element("select"), { options: [] }),
  "#search-sort": sort,
  "#search-status": status,
  "#search-results": results,
};
const column = Object.assign(new Element("select"), {
  name: "column",
  parentElement: {},
  options: [
    { value: "", dataset: {} },
    { value: "magiconline", dataset: { scopes: "text titles", aliases: "mtgo-articles" } },
  ],
});
const author = Object.assign(new Element("select"), {
  name: "author",
  parentElement: {},
  options: [
    { value: "", dataset: {} },
    { value: "writer", dataset: { scopes: "text titles", aliases: "old-name older-name" } },
  ],
});
controls["#search-filters"] = Object.assign(new Element("div"), {
  querySelectorAll: () => [column, author],
});
const byTerm = new Map();
const sortKeys = {};
const timeouts = new Set();
const browser = {
  document: {
    documentElement: { lang: "en" },
    querySelector: (selector) => controls[selector],
    createElement: (tagName) => new Element(tagName),
  },
  window: new Element("window"),
  location: new URL("https://archive.ormos.uk/en/search/"),
  URL,
  URLSearchParams,
  setTimeout: (callback) => {
    timeouts.add(callback);
    return callback;
  },
  clearTimeout: (callback) => timeouts.delete(callback),
  engine: { search: async (term) => ({ results: byTerm.get(term) ?? [] }) },
  fetch: async (path) => {
    assert.equal(path, "/pagefind/order/en.json");
    return { ok: true, json: async () => sortKeys };
  },
};
const { search } = runInNewContext(
  readFileSync(process.argv[2], "utf8") +
    '\\nengines.set("articles", Promise.resolve(engine)); ({ search });',
  browser,
);
const adjacent = [results.nextElementSibling, results.nextElementSibling?.nextElementSibling];
const more = adjacent.find((element) => element?.tagName === "button");
const pagingStatus = adjacent.find((element) => element?.role === "status");

function page(id) { return { url: `/${id}/`, meta: { title: id } }; }

function hit(id, date = "", read = () => page(id)) {
  sortKeys[id] = [id, date];
  const original = {
    id,
    async data() {
      // A copied result must not substitute for the Pagefind result.
      assert.equal(this, original);
      return read();
    },
  };
  return original;
}

function searchFor(term, hits, order = "relevance") {
  byTerm.set(term, hits);
  input.value = term;
  sort.value = order;
  return search();
}

function rows() {
  return results.children.map((item) => [
    item.children[0].textContent,
    item.children.find((child) => child.tagName === "time" ||
      child.textContent === "Undated")?.textContent ?? "",
  ]);
}

function showMore() { return more.listeners.click(); }
function pagingMessage() { return pagingStatus?.textContent; }
function series(prefix, count) {
  return Array.from({ length: count }, (_, index) => hit(`${prefix}-${index}`));
}

function deferred() {
  let resolve;
  const promise = new Promise((settle) => { resolve = settle; });
  return { promise, resolve };
}
"""


def _run_search(script: str, *arguments: str) -> None:
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required to test browser search")
    process = subprocess.run(
        [node, "--input-type=module", "-", str(_SEARCH_JS), *arguments],
        input=_HARNESS + script,
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert process.returncode == 0, process.stderr or process.stdout


def test_saved_search_uses_filter_aliases() -> None:
    """Restore renamed authors and columns without matching partial names."""
    _run_search(
        """
scope.options = sort.options = [];
browser.location.search = "?column=mtgo-articles&author=older-name";
browser.window.listeners.pageshow();
assert.equal(column.value, "magiconline");
assert.equal(author.value, "writer");
browser.location.search = "?column=magiconline&author=old-name";
browser.window.listeners.popstate();
assert.equal(column.value, "magiconline");
assert.equal(author.value, "writer");
browser.location.search = "?column=unknown&author=name";
browser.window.listeners.popstate();
assert.equal(column.value, "");
assert.equal(author.value, "");
"""
    )


def test_pagination_loads_available_rows_and_retries_rejections() -> None:
    """Render available rows and count the rows that still cannot load."""
    _run_search(
        """
let transientReads = 0;
let persistentReads = 0;
const available = series("available", 23);
await searchFor("Gideon", [
  hit("transient", "", () => {
    if (++transientReads === 1) throw new Error("Transient");
    return page("transient");
  }),
  hit("persistent", "", () => {
    persistentReads++;
    throw new Error("Persistent");
  }),
  hit("null", "", () => null),
  hit("external", "", () => ({
    ...page("external"), url: "https://example.com/",
  })),
  ...available,
]);

assert.equal(transientReads, 2);
assert.equal(persistentReads, 2);
assert.deepEqual(rows(), [["transient", ""], ...available.slice(0, 21).map(
  ({ id }) => [id, ""],
)]);
assert.equal(status.textContent, "Showing 22 of 27 results.");
assert.equal(pagingMessage(), "3 results could not load. Reload the page to retry.");
assert.equal(more.hidden, false);

await showMore();
assert.deepEqual(rows(), [["transient", ""], ...available.map(({ id }) => [id, ""])]);
assert.equal(status.textContent, "Showing 24 of 27 results.");
assert.equal(more.hidden, true);
"""
    )


def test_first_batch_failures_leave_later_results_available() -> None:
    """Allow pagination after every result in the first batch fails."""
    _run_search(
        """
const unavailable = Array.from({ length: 25 }, (_, index) =>
  hit(`unavailable-${index}`, "", () => { throw new Error("Unavailable"); }),
);
await searchFor("Gideon", [...unavailable, hit("later")]);

assert.deepEqual(rows(), []);
assert.equal(status.textContent, "Showing 0 of 26 results.");
assert.equal(pagingMessage(), "25 results could not load. Reload the page to retry.");
assert.equal(more.hidden, false);
assert.equal(more.disabled, false);

await showMore();
assert.deepEqual(rows(), [["later", ""]]);
assert.equal(status.textContent, "Showing 1 of 26 results.");
assert.equal(more.hidden, true);
"""
    )


def test_stalled_page_does_not_change_a_new_search() -> None:
    """Clear paging errors on a new search and ignore a stale result."""
    _run_search(
        """
const started = deferred();
const stalled = deferred();
await searchFor("old", [
  hit("unavailable", "", () => { throw new Error("Unavailable"); }),
  ...series("old-article", 24),
  hit("stalled", "", () => {
    started.resolve();
    return stalled.promise;
  }),
]);
assert.equal(pagingMessage(), "1 result could not load. Reload the page to retry.");
const oldPage = showMore();
await started.promise;

const replacement = series("new-article", 26);
await searchFor("new", replacement);
stalled.resolve(null);
await oldPage;

assert.deepEqual(rows(), replacement.slice(0, 25).map(({ id }) => [id, ""]));
assert.equal(status.textContent, "Showing 25 of 26 results.");
assert.equal(pagingMessage(), "");
assert.equal(more.hidden, false);
assert.equal(more.disabled, false);
"""
    )


def test_stalled_result_times_out_without_blocking_its_page() -> None:
    """Show the available row after a result stops responding."""
    _run_search(
        """
const started = deferred();
const pending = searchFor("Gideon", [
  hit("stalled", "", () => {
    started.resolve();
    return new Promise(() => {});
  }),
  hit("available"),
]);
await started.promise;
await new Promise(setImmediate);
assert.equal(timeouts.size, 1);
for (const timeout of timeouts) timeout();
await pending;

assert.deepEqual(rows(), [["available", ""]]);
assert.equal(status.textContent, "Showing 1 of 2 results.");
assert.equal(pagingMessage(), "1 result could not load. Reload the page to retry.");
assert.equal(timeouts.size, 0);
"""
    )


@pytest.mark.parametrize("order", ["newest", "oldest"])
def test_date_sort_keeps_dates_across_pages(order: str) -> None:
    """Keep the sorted rows and dates after the first result page."""
    _run_search(
        """
const order = process.argv[3];
const expected = Array.from({ length: 27 }, (_, index) => {
  const day = String(index + 1).padStart(2, "0");
  return [`article-${day}`, `2017-04-${day}`];
});
const hits = expected.map(([id, date]) => hit(id, date));
if (order === "newest") expected.reverse();
expected.push(["undated", "Undated"]);

await searchFor("Gideon", [hit("undated"), ...hits.reverse()], order);
assert.deepEqual(rows(), expected.slice(0, 25));
assert.equal(more.hidden, false);

await showMore();
assert.deepEqual(rows(), expected);
assert.equal(more.hidden, true);
""",
        order,
    )


def test_date_sort_uses_available_results_when_sort_fallback_fails() -> None:
    """Keep dated and undated rows when another result has no sort data."""
    _run_search(
        """
const unavailable = hit("unavailable", "", () => { throw new Error("Unavailable"); });
const undated = hit("undated");
delete sortKeys[unavailable.id];
delete sortKeys[undated.id];
await searchFor("Gideon", [
  unavailable,
  undated,
  hit("older", "2017-04-01"),
  hit("newer", "2017-04-30"),
], "newest");

assert.deepEqual(rows(), [
  ["newer", "2017-04-30"], ["older", "2017-04-01"], ["undated", "Undated"],
]);
assert.equal(status.textContent, "Showing 3 of 4 results.");
assert.equal(pagingMessage(), "1 result could not load. Reload the page to retry.");
"""
    )
