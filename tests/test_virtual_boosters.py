"""Exercise the Apocalypse pack generator with the archived set."""

import shutil
import subprocess
from pathlib import Path

import pytest


def test_virtual_boosters() -> None:
    """Keep the draw order stable and the last pack available across visits."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required to open virtual boosters")
    subprocess.run(
        [node, "--input-type=module"],
        cwd=Path(__file__).resolve().parents[1] / "sites/magic-invasion",
        check=True,
        timeout=10,
        text=True,
        input="""
import assert from "node:assert/strict";
import { cards, deal, openPack, readCollection } from "./booster.js";
import { sheets } from "./cards.js";

// A fixed seed makes the order of the cards reproducible.
const seed = Buffer.from("3068bbda0301829791149336420dc4f4", "hex");
assert.deepEqual(deal(seed), [
  "23246", "27657", "27179", "27178", "26810", "26760", "26795", "27137",
  "25971", "29303", "26788", "25853", "26757", "26800", "25852"
]);
assert.equal(cards.size, 143);
const rarities = new Map(Object.entries(sheets).flatMap(([rarity, sheet]) =>
  sheet.map(([id]) => [id, rarity])
));
const seen = new Set();
for (let i = 0; i < 500; i++) {
  seed.writeUInt16BE(i, 14);
  const pack = deal(seed);
  assert.equal(new Set(pack).size, 15);
  assert.deepEqual(pack.map(id => rarities.get(id)), [
    "rare", "uncommon", "uncommon", "uncommon", ...Array(11).fill("common")
  ]);
  for (const id of pack) seen.add(id);
}
assert.equal(seen.size, cards.size);

const data = new Map();
Object.defineProperty(globalThis, "localStorage", { value: {
  getItem: key => data.get(key) ?? null,
  setItem: (key, value) => data.set(key, value),
}});
const collection = readCollection();
assert.equal(collection.have.size, 0);
openPack(collection);
assert.deepEqual(collection.fresh, collection.pack);
const first = new Set(collection.pack);
openPack(collection);
assert.deepEqual(collection.fresh, collection.pack.filter(id => !first.has(id)));
assert.equal(collection.have.size, first.size + collection.fresh.length);
assert.deepEqual(readCollection(), collection);
""",
    )
