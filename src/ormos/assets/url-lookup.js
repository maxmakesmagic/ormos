const form = document.querySelector("#url-lookup");
const input = document.querySelector("#lookup-address");
const button = form.querySelector("button");
const status = document.querySelector("#url-lookup-status");
const permalink = /^\/id\/[A-Za-z0-9_~-][A-Za-z0-9._~-]*$/;
const duelistPage = /^\/the-duelist(?:\/issue-[1-9][0-9]*)?$/;
const setPage = /^\/sets(?:\/[A-Za-z0-9_~-][A-Za-z0-9._~-]*)+(?:#[A-Za-z0-9_~-][A-Za-z0-9._~-]*)?$/;
const replay = /^https?:\/\/web\.archive\.org\/web\/\d{1,14}(?:[a-z]{1,8}_)?\/(https?:\/\/.+)$/i;

function urlSpellings(address) {
  const source = address.trim();
  if (!/^https?:\/\//i.test(source)) return [];
  let url;
  try {
    url = new URL(source);
  } catch {
    return [];
  }
  if (url.username || url.password) return [];

  const serialized = url.href;
  url.hash = "";
  const spellings = [source, serialized, source.split("#", 1)[0], url.href];
  const alternate = url.protocol === "http:" ? "https:" : "http:";
  return [...new Set([...spellings, ...spellings.map((value) => value.replace(/^https?:/i, alternate))])];
}

async function hashUrl(url) {
  // Match DeeKay's exact URL hash format.
  const bytes = new TextEncoder().encode(url);
  const hash = await crypto.subtle.digest("SHA-1", bytes);
  return Array.from(new Uint8Array(hash), (byte) => byte.toString(16).padStart(2, "0")).join("");
}

async function loadShard(prefix) {
  const response = await fetch(`/assets/url-lookup/${prefix}.json`);
  if (!response.ok) throw new Error("Could not load the URL index.");
  return response.json();
}

async function lookup(candidates, {hashed = false, replace = false} = {}) {
  const shards = new Map();
  button.disabled = true;
  input.readOnly = true;
  status.textContent = "Looking up the page…";
  try {
    for (const candidate of candidates) {
      const hash = hashed ? candidate : await hashUrl(candidate);
      const prefix = hash.slice(0, 2);
      if (!shards.has(prefix)) shards.set(prefix, await loadShard(prefix));
      const destination = shards.get(prefix)[hash.slice(2)];
      if (destination === undefined) continue;
      if (typeof destination !== "string" || !(permalink.test(destination) || setPage.test(destination) || duelistPage.test(destination))) {
        throw new Error("Invalid archive permalink.");
      }
      if (replace) location.replace(destination);
      else location.assign(destination);
      return;
    }
    status.textContent = "No matching page in Ormos.";
  } catch {
    status.textContent = "The lookup is unavailable. Try again.";
  } finally {
    button.disabled = false;
    input.readOnly = false;
  }
}

function lookupUrl(replace = false) {
  const spellings = urlSpellings(input.value);
  // Try the dated capture first because Wizards reused some product URLs.
  const capture = input.value.trim().match(replay);
  if (capture) spellings.push(...urlSpellings(capture[1]));
  if (spellings.length) lookup(spellings, {replace});
  else status.textContent = "Enter a complete URL that starts with http:// or https://.";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!button.disabled) lookupUrl();
});
status.textContent = "";
form.hidden = false;

const parameters = new URLSearchParams(location.search);
if (parameters.has("url")) {
  input.value = parameters.get("url");
  lookupUrl(true);
} else if (parameters.has("hash")) {
  const hash = parameters.get("hash").trim().toLowerCase();
  if (/^[0-9a-f]{40}$/.test(hash)) lookup([hash], {hashed: true, replace: true});
  else status.textContent = "This lookup link has an invalid hash.";
}
