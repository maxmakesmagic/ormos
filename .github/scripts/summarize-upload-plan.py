"""Write the R2 upload plan counts as Markdown."""

import argparse
import json
from collections import Counter
from pathlib import Path


def main() -> None:
    """Summarize additions, changes, and removals from the plan files."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="Upload plan directory")
    plan = parser.parse_args().plan

    with (plan / "upload.ndjson").open(encoding="utf-8") as uploads:
        counts = Counter(json.loads(line)["change"] for line in uploads)
    with (plan / "removed.ndjson").open(encoding="utf-8") as removals:
        removed = sum(1 for _ in removals)

    added, changed = counts["added"], counts["changed"]
    total = added + changed + removed
    print(f"""### R2 upload plan

| Total | Added | Changed | Removed |
| ---: | ---: | ---: | ---: |
| {total:,} | {added:,} | {changed:,} | {removed:,} |
""")


if __name__ == "__main__":
    main()
