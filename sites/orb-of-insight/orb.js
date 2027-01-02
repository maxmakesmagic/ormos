import { counts } from "./words.js";

export const sets = {
  tor: "Torment",
  ons: "Onslaught",
  scg: "Scourge",
  "5dn": "Fifth Dawn",
  unh: "Unhinged",
  sok: "Saviors of Kamigawa",
  gpt: "Guildpact",
};

export function occurrences(set, term) {
  const query = term.trim().toLowerCase()
    .replaceAll("’", "'").replaceAll("−", "-").replace(/[{}]/g, "");
  if (!query || /\s/.test(query)) return null;
  const words = counts[set];
  return Object.hasOwn(words, query) ? words[query] : 0;
}
