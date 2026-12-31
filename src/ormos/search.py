"""Validate the archive's list of canonical search paths."""

from __future__ import annotations

import json
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable
    from pathlib import Path

    from .content import Document


def validate_search_plan(documents: Iterable[Document], path: Path) -> None:
    """Require each canonical page exactly once, including excluded pages."""
    plan = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(plan, dict)
        or plan.get("version") != 1
        or not isinstance(plan.get("shards"), list)
    ):
        raise ValueError(f"Unsupported search plan in {path}")

    expected = {document.path for document in documents}
    seen: set[str] = set()
    previous = 0
    for shard in plan["shards"]:
        if not isinstance(shard, dict) or not isinstance(shard.get("name"), str):
            # The CLI reports invalid plan data through ValueError.
            raise ValueError(f"Invalid search shard in {path}")  # noqa: TRY004
        name = shard["name"]
        match = re.fullmatch(r"part-([0-9]{3,})", name)
        if match is None:
            raise ValueError(f"Invalid search shard name {name!r} in {path}")
        number = int(match[1])
        if number <= previous or name != f"part-{number:03}":
            raise ValueError(f"Unordered search shard name {name!r} in {path}")
        members = shard.get("paths")
        if not isinstance(members, list) or not members:
            raise ValueError(f"Search shard {name} has no members")
        for member in members:
            if not isinstance(member, str) or member not in expected or member in seen:
                raise ValueError(
                    f"Unexpected or repeated search path {member!r} in {path}"
                )
            seen.add(member)
        previous = number

    if seen != expected:
        raise ValueError(
            f"Search plan is missing {len(expected - seen):,} canonical paths in {path}"
        )
