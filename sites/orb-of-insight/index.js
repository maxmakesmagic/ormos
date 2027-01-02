import { occurrences, sets } from "./orb.js";

const form = document.createElement("form");
form.innerHTML = [
  '<label>Set<select name="set"></select></label>',
  '<label>Search term<input name="term" type="text" required maxlength="60" autocomplete="off" spellcheck="false"></label>',
  '<button>Consult the Orb</button>',
  '<output aria-live="polite"></output>',
].join("");
document.getElementById("orb").replaceChildren(form);

const select = form.elements.set;
const input = form.elements.term;
const output = form.querySelector("output");

for (const [code, name] of Object.entries(sets)) {
  select.add(new Option(name, code));
}

function consult() {
  const term = input.value.trim();
  const set = select.value;
  const total = occurrences(set, term);
  if (total === null) {
    input.setCustomValidity("Enter one term without spaces.");
    input.reportValidity();
    return;
  }
  const times = total === 1 ? "once" : total + " times";
  output.textContent = "“" + term + "” occurs " + times + " in " + sets[set] + ".";
  history.replaceState(null, "", "?" + new URLSearchParams({ set, term }));
}

function clearResult() {
  input.setCustomValidity("");
  output.textContent = "";
}

form.addEventListener("input", clearResult);
form.addEventListener("submit", event => {
  event.preventDefault();
  consult();
});
select.addEventListener("change", () => {
  if (input.value.trim()) consult();
});

// Article links select a set. Shared searches also include the term.
function loadSearch() {
  const params = new URLSearchParams(location.search);
  const code = location.hash.slice(1) || params.get("set");
  select.value = Object.hasOwn(sets, code) ? code : "sok";
  clearResult();
  input.value = (params.get("term") ?? (code ? "" : "cards")).slice(0, input.maxLength);
  if (input.value) consult();
}

loadSearch();
window.addEventListener("hashchange", loadSearch);
