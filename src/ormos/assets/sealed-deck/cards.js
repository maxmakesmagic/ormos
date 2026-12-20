// Column order and land calculations from Wizards' SealedDeckBuilder.js.
const colors = [..."WUBRG"];
const colorOrder = [...colors, "WU", "UB", "BR", "RG", "WG", "WB", "UR", "BG", "WR", "UG", "C"];
const types = ["Creature", "Artifact", "Enchantment", "Instant", "Sorcery", "Land", "Planeswalker"];
const hybrid = /\([WUBRG]\/[WUBRG]\)/g;

// The original compared strings directly, placing Ætherize after the Latin A–Z.
function compare(a, b) {
  return a < b ? -1 : a > b ? 1 : 0;
}

export function cardInfo({ cost, type, rarity }) {
  const color = colors.filter((symbol) => cost.includes(symbol)).join("") || "C";
  // Hybrid mana (e.g. "(G/U)") counts once, and X is zero outside the stack.
  const cmc = (parseInt(cost, 10) || 0) + cost.replace(hybrid, "H").replace(/[\dX]/g, "").length;
  const kind = types.find((name) => type.includes(name));
  return { color, cmc, kind, type, rarity, cost };
}

export function sortCards(cards, by) {
  const columns = Array.from({ length: 7 }, () => []);
  let commons = 0;
  let uncommons = 0;
  for (const card of cards) {
    let column;
    switch (by) {
      case "COL":
        column = card.color.length > 1 ? 6 : "WUBRGC".indexOf(card.color);
        break;
      case "CMC":
        column = Math.max(0, Math.min(6, card.cmc - 1));
        break;
      case "TYPE":
        column = types.indexOf(card.kind);
        break;
      case "RARITY":
        // Commons occupy three stacks and uncommons occupy two, dealt in pack order.
        if (card.rarity === "Common") column = commons++ % 3;
        else if (card.rarity === "Uncommon") column = 3 + uncommons++ % 2;
        else column = card.rarity === "Rare" ? 5 : 6;
        break;
    }
    columns[column].push(card);
  }
  for (const column of columns) {
    column.sort((a, b) =>
      colorOrder.indexOf(a.color) - colorOrder.indexOf(b.color)
      || a.cmc - b.cmc || compare(a.name.toLowerCase(), b.name.toLowerCase())
    );
  }
  return columns;
}

export function isHidden(card, hidden) {
  const type = { Creature: "Cr", Artifact: "A", Instant: "S", Sorcery: "S" }[card.kind] || "O";
  // Theros enchantment creatures and artifacts also match the "Other" filter.
  if (hidden.has("O") && card.type.includes("Enchantment")) return true;
  return hidden.has(type) || [...card.color].every((color) => hidden.has(color));
}

export function suggestLands(cards) {
  // Wizards counted only single-color symbols when suggesting basic lands.
  const costs = cards.map((card) => card.cost).join("").replace(hybrid, "");
  const counts = colors.map((symbol) => costs.split(symbol).length - 1);
  const total = counts.reduce((sum, n) => sum + n, 0);
  if (!total) return counts;
  // The original uses 43.8% land, then rounds each color's share of any shortfall.
  const spells = cards.filter((card) => card.kind !== "Land").length;
  const lands = counts.map((count) => Math.round(count / total * spells * (0.438 / (1 - 0.438))));
  const remaining = Math.max(0, 40 - cards.length - lands.reduce((sum, n) => sum + n, 0));
  return lands.map((n, i) => n + Math.round(counts[i] / total * remaining));
}

export function decklist(cards, basics) {
  const lands = new Map(Object.entries(basics).filter(([, n]) => n).sort());
  const creatures = new Map();
  const spells = new Map();
  for (const { kind, name } of [...cards].sort((a, b) => compare(a.name, b.name))) {
    const group = kind === "Land" ? lands : kind === "Creature" ? creatures : spells;
    group.set(name, (group.get(name) || 0) + 1);
  }
  return { Lands: lands, Creatures: creatures, "Other Spells": spells };
}
