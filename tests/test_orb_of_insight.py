"""Compare the reconstructed Orb with answers from the original articles."""

import shutil
import subprocess
from pathlib import Path

import pytest


def test_orb_of_insight() -> None:
    """Keep the published counts and the Fifth Dawn rules for whole terms."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required to consult the Orb of Insight")
    subprocess.run(
        [node, "--input-type=module"],
        cwd=Path(__file__).resolve().parents[1] / "sites/orb-of-insight",
        check=True,
        timeout=10,
        text=True,
        input="""
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { sets, occurrences } from "./orb.js";

const sources = readFileSync("sources.jsonl", "utf8").trim().split("\\n").map(JSON.parse);
assert.deepEqual(sources.map(row => row.path), Object.keys(sets).map(code => "/orb-of-insight#" + code));

// In the Beginning, Prerelease Prep, and Birth of a Notion.
assert.equal(occurrences("tor", "protection"), 11);
assert.equal(occurrences("sok", "CARDS"), 56);
const lands = ["plains", "forest", "island", "swamp", "mountain"];
assert.deepEqual(lands.map(land => occurrences("scg", land + "cycling")), [2, 2, 1, 1, 1]);

assert.equal(occurrences("5dn", "1RR"), 2);
assert.equal(occurrences("5dn", "{1}{R}{R}"), 2);
assert.equal(occurrences("5dn", "+1/+1"), 26);
assert.equal(occurrences("5dn", "2/1"), 3);
assert.equal(occurrences("5dn", "arc"), 0);
assert.equal(occurrences("5dn", "two words"), null);
assert.equal(occurrences("5dn", "constructor"), 0);
assert.equal(occurrences("ons", "morph"), 93);
assert.equal(occurrences("unh", "donkey"), 8);

// This word appears only in Guildpact flavor text.
assert.equal(occurrences("gpt", "admission"), 1);
""",
    )
