"""Test browser search with controlled responses from the search API."""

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
    this.value = "";
    this.dataset = {};
    this.parentElement = {};
  }
  focus() {}
  get options() { return this.tagName === "select" ? this.children : undefined; }
  get selectedOptions() { return this.options.filter(option => option.value === this.value); }
  addEventListener(event, callback) { this.listeners[event] = callback; }
  append(...children) { this.children.push(...children); }
  replaceChildren(...children) { this.children = children; }
  setAttribute(name, value) { this[name] = value; }
  getAttribute(name) { return this[name]; }
}

function select(name, ...values) {
  const el = new Element("select");
  el.name = name;
  el.append(...values.map(value => typeof value === "string" ? { value, dataset: {} } : value));
  el.value = el.options[0].value;
  return el;
}

function field(name) {
  const field = new Element("input");
  field.name = name;
  return field;
}
const input = new Element("input");
const kind = ["", "article", "video", "podcast"].map(value => ({ value }));
kind.value = "";
const sort = select("sort", "relevance", "newest", "oldest", "title-asc", "title-desc");
const language = select("lang",
  {value: "en", dataset: {path: "/search"}}, {value: "fr", dataset: {path: "/search/fr"}},
  {value: "hu", dataset: {path: "/search/hu", transcriptsOnly: ""}},
  {value: "hun", dataset: {path: "/search/hun"}});
const column = field("column");
column.list = select("columns", {
  value: "Magic Online", dataset: { key: "magiconline", scopes: "text titles", aliases: "mtgo-articles" },
});
const author = field("author");
author.list = select("authors", {
  value: "Writer", dataset: { key: "writer", scopes: "text titles", aliases: "old-name older-name" },
});
const year = select("year", "", {value: "2002", textContent:"2002", dataset:{scopes:"text video"}});
const advanced = new Element("form");
const fields = { kind, q: field("q"), title: field("title"), body: field("body"),
                 column, author, year, lang: language };
advanced.reset = () => {
  for (const control of Object.values(fields)) control.value = "";
  language.value = "en";
};
advanced.elements = fields;
advanced.querySelectorAll = () => [column, author, year];
const event = { preventDefault() {} };
const submit = () => advanced.listeners.submit(event);
const status = new Element("p");
const results = new Element("ol");
const more = new Element("button");
results.dataset.endpoint = "https://search.ormos.uk/v1/search";
const controls = {
  "#advanced-search": advanced,
  "#search-view": new Element("div"),
  "#edit-search": new Element("button"),
  "#search-cancel": new Element("button"),
  "#search-clear": new Element("button"),
  "#query": input,
  "#search-language": language,
  "#search-sort": sort,
  "#search-status": status,
  "#search-results": results,
  "#search-more": more,
};
const requests = [];
const timeouts = new Set();
const browser = {
  document: {
    documentElement: { lang: "en" },
    querySelector: selector => controls[selector],
    querySelectorAll: () => column.list.options,
    createElement: tag => new Element(tag),
  },
  window: new Element("window"),
  location: new URL("https://archive.ormos.uk/search"),
  history: { pushState: (_, title, url) => { browser.location = url; } },
  URL, URLSearchParams, AbortController,
  setTimeout: callback => { timeouts.add(callback); return callback; },
  clearTimeout: callback => timeouts.delete(callback),
  fetch: async (url, options) => {
    requests.push({ url, ...options, body: JSON.parse(options.body) });
    return respond();
  },
};
const { search } = runInNewContext(
  readFileSync(process.argv[2], "utf8") + '\\n({ search });', browser,
);
function response(items = [], more = false, page = 1) {
  return { ok: true, status: 200, json: async () => ({items, more, page, revision: "abc"}) };
}
function error(status, error) {
  return { ok: false, status, json: async () => ({error}) };
}
let respond = () => response();
function hit(title) {
  return {url: "/" + title, title, lang: "en", kind: "article", authors: ["Writer"],
          column: "magiconline", date: "2002-09-23", excerpt: ""};
}
function searchFor(term, reply, scope = "text") {
  browser.location.search = new URLSearchParams({q:term, scope, sort:sort.value});
  respond = () => reply;
  return search();
}
function showMore(reply) {
  respond = () => reply;
  return more.listeners.click();
}
function titles() { return results.children.map(row => row.children[0].textContent); }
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
browser.location.search = "?column=mtgo-articles&author=older-name";
browser.window.listeners.pageshow({persisted: false});
assert.equal(requests[0].body.q, 'column:"magiconline" author:"writer"');
assert.equal(input.value, requests[0].body.q);
browser.location.search = "?column=magiconline&author=old-name";
await browser.window.listeners.popstate();
assert.equal(requests[1].body.q, requests[0].body.q);
controls["#edit-search"].listeners.click();
assert.equal(column.value, "Magic Online");
assert.equal(author.value, "Writer");
browser.location.search = "?column=unknown&author=name";
await browser.window.listeners.popstate();
assert.equal(column.value, "");
assert.equal(author.value, "");
assert.equal(requests.length, 2);
assert.deepEqual(titles(), []);
"""
    )


def test_advanced_search_builds_one_editable_query() -> None:
    """Preview the terms and navigate to the same URL as a typed search."""
    _run_search(
        r"""
await search();
assert.equal(advanced.hidden, false);
fields.title.value = "Tribal";
author.value = "Mark Rosewater";
year.value = "2002";
advanced.listeners.input({ target: year });
const q = 'title:"Tribal" author:"Mark Rosewater" year:2002';
assert.equal(input.value, q);
assert.equal(requests.length, 0);
let next;
browser.location.assign = url => { next = url; };
submit();
assert.equal(next.pathname, "/search");
assert.deepEqual([...next.searchParams], [["q", q]]);
assert.equal(requests.length, 0);
browser.location = next;
await search();
assert.equal(advanced.hidden, true);
assert.equal(input.value, q);
const first = requests[0];
assert.equal(first.url, results.dataset.endpoint);
assert.equal(first.method, "POST");
assert.equal(first.headers["Content-Type"], "application/json");
assert.deepEqual(first.body, {q, scope:"text", lang:"en", sort:"relevance", page:1});
sort.value = "newest";
await sort.listeners.change();
assert.equal(requests[1].body.q, q);
assert.equal(input.value, q);
assert.equal(browser.location.searchParams.get("q"), q);
controls["#edit-search"].listeners.click();
assert.equal(fields.title.value, "Tribal");
assert.equal(author.value, "Mark Rosewater");
assert.equal(year.value, "2002");
controls["#search-clear"].listeners.click();
assert.equal(input.value, "");
assert.equal(author.value, "");
controls["#search-cancel"].listeners.click();
assert.equal(input.value, q);
assert.equal(requests.length, 2);
"""
    )


def test_advanced_search_preserves_typed_expressions() -> None:
    """Keep literal quotes separate from typed regular expressions and repeated terms."""
    _run_search(
        r"""
const q = 'body:/^Black\\s+Lotus/i author:"A Writer" author:"B Writer"';
await searchFor(q, response());
controls["#edit-search"].listeners.click();
assert.equal(fields.q.value, q);
fields.title.value = 'The "Best" Card';
fields.body.value = "Black Lotus";
let next;
browser.location.assign = url => { next = url; };
submit();
const expected = 'title:"The \\"Best\\" Card" body:"Black Lotus" ' + q;
assert.equal(next.searchParams.get("q"), expected);
browser.location = next;
await search();
assert.equal(input.value, expected);
controls["#edit-search"].listeners.click();
assert.equal(fields.title.value, 'The "Best" Card');
assert.equal(fields.body.value, "Black Lotus");
assert.equal(fields.q.value, q);
"""
    )


def test_alternatives_keep_form_filters_on_both_branches() -> None:
    """Adding a year must constrain both alternatives, even after a second edit."""
    _run_search(
        r"""
const q = 'column:feature OR column:magiconline';
await searchFor(q, response());
controls["#edit-search"].listeners.click();
assert.equal(fields.q.value, q);
assert.equal(column.value, "");
year.value = "2002";
advanced.listeners.input({target: year});
assert.equal(input.value, 'year:2002 (' + q + ')');
let next;
browser.location.assign = url => { next = url; };
submit();
browser.location = next;
browser.location.assign = url => { next = url; };
await search();
controls["#edit-search"].listeners.click();
assert.equal(year.value, "2002");
assert.equal(fields.q.value, '(' + q + ')');
submit();
assert.equal(next.searchParams.get("q"), 'year:2002 (' + q + ')');
for (const text of ['year>=2001 year<2010', 'body:/Black (or White)/i', '"One OR Two"', '(A OR B)']) {
  fields.q.value = text;
  submit();
  assert.equal(next.searchParams.get("q"), 'year:2002 ' + text);
}
fields.q.value = '(A or B)or(C or D)';
submit();
assert.equal(next.searchParams.get("q"), 'year:2002 ((A or B)or(C or D))');
browser.location.search = "?column=magiconline&q=Vanguard+or+Online";
await search();
assert.equal(input.value, 'column:"magiconline" (Vanguard or Online)');
"""
    )


def test_advanced_search_format_and_language() -> None:
    """Only include the terms that apply to the selected format."""
    _run_search(
        """
await search();
fields.title.value = "Tribal";
author.value = "Writer";
kind.value = "video";
advanced.listeners.input({ target: {name:"kind"} });
assert.equal(author.disabled, true);
assert.equal(fields.title.disabled, true);
assert.equal(input.value, "kind:video");
language.value = "fr";
let next;
browser.location.assign = url => { next = url; };
submit();
assert.equal(next.pathname, "/search/fr");
assert.deepEqual([...next.searchParams], [["q", "kind:video lang:fr"]]);
assert.equal(requests.length, 0);
"""
    )


def test_transcript_language_label() -> None:
    """Distinguish the Hungarian video transcripts from the Hungarian articles."""
    _run_search(
        """
assert.equal(language.options.find(o => o.value === "hu").textContent, "Hungarian (transcripts only)");
assert.equal(language.options.find(o => o.value === "hun").textContent, "Hungarian");
"""
    )


@pytest.mark.parametrize(
    "order", ["relevance", "newest", "oldest", "title-asc", "title-desc"]
)
def test_order_and_revision_across_pages(order: str) -> None:
    """Keep the server order and the selected index when appending results."""
    _run_search(
        """
const order = process.argv[3];
sort.value = order;
const first = Array.from({length:25}, (_, i) => hit("article-" + (24 - i)));
await searchFor("Gideon", response(first, true));
assert.equal(requests[0].body.sort, order);
assert.equal("revision" in requests[0].body,false);
assert.deepEqual(titles(),first.map(item=>item.title));
assert.equal(status.textContent,"Showing the first 25 results");
assert.equal(more.hidden,false);
await showMore(response([hit("last")],false,2));
assert.deepEqual(requests[1].body, {...requests[0].body, page:2, revision:"abc"});
assert.deepEqual(titles(),[...first.map(item=>item.title),"last"]);
assert.equal(status.textContent,"26 results");
assert.equal(more.hidden,true);
await sort.listeners.change();
assert.equal(requests[2].body.page,1);
assert.equal(browser.location.searchParams.get("sort"), order === "relevance" ? null : order);
""",
        order,
    )


def test_render_only_archive_links_and_plain_text() -> None:
    """Treat text from the API as text and skip links to other sites."""
    _run_search(
        """
const article = {...hit("article"), title:"<img>", excerpt:"<b>Test</b>"};
const video = {...hit("video"), date:"", column:"", kind:"video", lang:"ja",
               event:"Pro Tour Kobe", authors:[]};
const invalid = ["https://example.com", "//example.com", "/..//example.com"]
  .map(url => ({...hit("bad"), url}));
await searchFor("Magic", response([article,video,...invalid]));
assert.deepEqual(titles(),["<img>","video"]);
const [first,second] = results.children;
assert.equal(first.children[0].href,"/article");
assert.equal(first.children[2].textContent,"<b>Test</b>");
assert.equal(first.children[1].children[0],"Writer · Magic Online · ");
assert.equal(first.children[1].children[1].dateTime,"2002-09-23");
assert.equal(second.children[1].children.join(""),"Video · Pro Tour Kobe · JA · Undated");
await searchFor("Magic", response([article]), "titles");
assert.equal(results.children[0].children.length,2);
"""
    )


def test_failed_page_retries_and_expired_revision_restarts() -> None:
    """Keep earlier results until the reader starts a fresh search."""
    _run_search(
        """
await searchFor("Magic", response([hit("old")],true));
await showMore(error(503,"Unavailable"));
assert.deepEqual(titles(),["old"]);
assert.equal(more.textContent,"Try again");
assert.equal(more.disabled,false);
await showMore(error(409,"This index expired."));
assert.deepEqual(requests[1].body,requests[2].body);
assert.equal(status.textContent,"This index expired.");
assert.equal(more.textContent,"Restart search");
assert.equal(more.hidden,false);
await showMore(response([hit("new")]));
assert.equal(requests[3].body.page,1);
assert.equal("revision" in requests[3].body,false);
assert.deepEqual(titles(),["new"]);
assert.equal(status.textContent,"1 result");
await searchFor("title:/",error(400,"Close the slashes."));
assert.deepEqual(titles(),[]);
assert.equal(status.textContent,"Close the slashes.");
assert.equal(more.hidden,true);
"""
    )


def test_stalled_page_does_not_change_a_new_search() -> None:
    """Ignore a response that arrives after the reader starts another search."""
    _run_search(
        """
await searchFor("old", response([hit("first")],true));
let finish;
const stale = showMore(new Promise(resolve => { finish = resolve; }));
assert.equal(more.disabled,true);
await searchFor("new",response([hit("replacement")]));
assert.equal(requests[1].signal.aborted,true);
finish(response([hit("obsolete")],true,2));
await stale;
assert.deepEqual(titles(),["replacement"]);
assert.equal(status.textContent,"1 result");
assert.equal(more.hidden,true);
assert.equal(more.disabled,false);
assert.equal(timeouts.size,0);
"""
    )


def test_timeout_offers_retry() -> None:
    """Cancel a stalled request and allow the reader to retry the same page."""
    _run_search(
        """
browser.location.search = "?q=Magic";
respond = () => new Promise((resolve,reject) => {
  requests[0].signal.addEventListener("abort", () => reject(new Error("Aborted")));
});
const pending = search();
assert.equal(timeouts.size,1);
for (const timeout of timeouts) timeout();
await pending;
assert.equal(status.textContent,"Search timed out.");
assert.equal(timeouts.size,0);
assert.equal(more.hidden,false);
await showMore(response([]));
assert.deepEqual(requests[1].body, requests[0].body);
assert.match(status.textContent,/No results/);
assert.equal(more.hidden,true);
"""
    )


def test_history_restores_the_query_that_produced_the_cached_results() -> None:
    """Keep the loaded pages and restore the search bar without another request."""
    _run_search(
        """
const q = 'body:/Magic (Online|Missile)/ -column:treasure-chests -column:player-rewards';
await searchFor(q, response([hit("one")], true));
await showMore(response([hit("two")], false, 2));
for (const next of ["", "title:Tribal"]) {
  input.value = next;
  browser.window.listeners.pageshow({persisted: true});
  assert.equal(input.value, q);
  assert.deepEqual(titles(), ["one", "two"]);
  assert.equal(requests.length, 2);
}
controls["#edit-search"].listeners.click();
fields.q.value = "Vanguard";
advanced.listeners.input({target: fields.q});
browser.window.listeners.pageshow({persisted: true});
assert.equal(input.value, "Vanguard");
"""
    )
