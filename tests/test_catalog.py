"""Catalog checks: python tests/test_catalog.py (seconds; needs Model-Gc's catalog locally or network access)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import catalog  # noqa: E402

# Searches that must find known studies. Add a case whenever a search misses something it should find.
MUST_FIND = [
    (["inputs", "ledger"], "PV", "PV000"),
    (["influence", "algebra"], "PV", "PV000"),
    (["causal", "set"], "Model-Gc", "EX-GC187"),
    (["Friedmann"], "Model-Gc", "EX-GC179"),
    (["Poisson", "graviton"], "Model-Gc", "EX-GC137"),
]


def main():
    failures = catalog.check()
    for terms, repo, rid in MUST_FIND:
        hits = catalog.search(terms)
        if not any(h[0] == repo and h[1].startswith(rid) for h in hits):
            failures.append(f"search {terms} did not find {repo} {rid}")
    for f in failures:
        print("FAIL:", f)
    print("all passed" if not failures else f"{len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
