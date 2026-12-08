#!/usr/bin/env python3
"""Check that every in-scope SOC 2 criterion maps to at least one control,
and every control maps to a policy and a real criterion.

Usage:  python3 scripts/coverage_check.py [path/to/controls.csv]
Exit code 1 if there are gaps, so it can run in CI on every pull request.
Standard library only.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

IN_SCOPE = (
    [f"CC1.{i}" for i in range(1, 6)] + [f"CC2.{i}" for i in range(1, 4)]
    + [f"CC3.{i}" for i in range(1, 5)] + [f"CC4.{i}" for i in range(1, 3)]
    + [f"CC5.{i}" for i in range(1, 4)] + [f"CC6.{i}" for i in range(1, 9)]
    + [f"CC7.{i}" for i in range(1, 6)] + ["CC8.1"]
    + [f"CC9.{i}" for i in range(1, 3)]
    + [f"A1.{i}" for i in range(1, 4)]   # Availability
    + [f"C1.{i}" for i in range(1, 3)]   # Confidentiality
)

def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "03-controls" / "controls.csv"
    coverage = defaultdict(list)
    problems = []
    statuses = defaultdict(int)

    with path.open(newline="") as fh:
        for row in csv.DictReader(fh):
            cid = row["Control ID"]
            statuses[row["Status"]] += 1
            if not row["Policy"].strip():
                problems.append(f"{cid}: no policy")
            if not row["Owner"].strip():
                problems.append(f"{cid}: no owner")
            for crit in (c.strip() for c in row["TSC mapping"].split(";")):
                if crit not in IN_SCOPE:
                    problems.append(f"{cid}: maps to {crit!r}, which is not an in-scope criterion")
                coverage[crit].append(cid)

    gaps = [c for c in IN_SCOPE if not coverage[c]]
    total = sum(statuses.values())

    print(f"Controls: {total}")
    for s, n in sorted(statuses.items()):
        print(f"  {s:<12} {n:>3}  ({n / total:.0%})")
    print(f"\nCriteria in scope: {len(IN_SCOPE)}   covered: {len(IN_SCOPE) - len(gaps)}")
    thin = [c for c in IN_SCOPE if len(coverage[c]) == 1]
    if thin:
        print(f"Covered by only one control (worth a second look): {', '.join(thin)}")
    for g in gaps:
        print(f"GAP: {g} has no control")
    for p in problems:
        print(f"PROBLEM: {p}")
    return 1 if gaps or problems else 0

if __name__ == "__main__":
    sys.exit(main())
