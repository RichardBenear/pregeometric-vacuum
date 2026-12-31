"""Catalog checks: python tests/test_catalog.py (seconds; needs Model-Gc's catalog locally or network access)."""
import sys
import io
import os
import subprocess
from contextlib import redirect_stdout
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import catalog  # noqa: E402
import history  # noqa: E402

# Searches that must find known studies. Add a case whenever a search misses something it should find.
MUST_FIND = [
    (["observable", "locality"], "PV", "PV000"),
    (["inputs", "ledger"], "PV", "PV000"),
    (["influence", "algebra"], "PV", "PV000"),
    (["causal", "set"], "Model-Gc", "EX-GC187"),
    (["Friedmann"], "Model-Gc", "EX-GC179"),
    (["Poisson", "graviton"], "Model-Gc", "EX-GC137"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    failures = catalog.check()
    # Exercise the real CLI in a legacy Windows pipe, including a Greek character.
    pipe = subprocess.run([sys.executable, str(catalog.ROOT / "tools/catalog.py"),
                           "--search", "causal", "set"], env=dict(os.environ, PYTHONIOENCODING="cp1252"),
                          stdout=subprocess.PIPE, check=True)
    if "EX-GC187" not in pipe.stdout.decode("utf-8"):
        failures.append("Windows UTF-8 retrieval")

    with patch.object(history, "folder", return_value=catalog.ROOT / "missing-example"):
        out = io.StringIO()
        with redirect_stdout(out):
            history.search_archives(["abc"], catalog.matches)
        if out.getvalue().count("NOT SEARCHED") != 2:
            failures.append("missing archive coverage was not disclosed")
    with redirect_stdout(io.StringIO()):
        local = catalog.search(["hypotheses"], include_modelgc=False)
    if not local or any(row[0] != "PV" for row in local):
        failures.append("local-only search")
    for terms, repo, rid in MUST_FIND:
        with redirect_stdout(io.StringIO()):
            hits = catalog.search(terms)
        if not any(h[0] == repo and h[1].startswith(rid) for h in hits):
            failures.append(f"search {terms} did not find {repo} {rid}")
    if "--history" in sys.argv:
        for name, terms in [("ModelG", ["hypergraph"]), ("StochasticVacuum", ["stochastic", "vacuum"])]:
            hits = history.search_archives(terms, catalog.matches)
            if not any(r[0] == name and r[4].startswith("https://github.com/RichardBenear/" + name + "/") for r in hits):
                failures.append(f"archive retrieval failed for {name}")
    for f in failures:
        print("FAIL:", f)
    print("all passed" if not failures else f"{len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
