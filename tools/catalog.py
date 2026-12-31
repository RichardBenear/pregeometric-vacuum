"""Search the PVP and Model-Gc catalogs and two historical Markdown archives.

  python tools/catalog.py --search <terms>   records containing every term
  python tools/catalog.py --sync-history     fetch missing archive checkouts with Git
  python tools/catalog.py --check            consistency checks for catalog/index.csv

Model-Gc's RESEARCH_CATALOG.csv is read from, in order: the path in the environment variable PV_MODELGC_PATH (a
checkout folder), a sibling checkout (../Model-Gc or ../model-gc), or a download of the public file on GitHub
(cached in .cache/, which is gitignored). Search with --local for PVP only. See docs/LINEAGE.md.
"""
import csv
import io
import os
import re
import sys
import urllib.request
from pathlib import Path

if __package__:
    from .history import search_archives, sync
else:
    from history import search_archives, sync

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "catalog" / "index.csv"
FIELDS = ["id", "date", "owner", "status", "title", "question", "finding", "limitations", "keywords", "related",
          "report"]
MODELGC_URL = "https://raw.githubusercontent.com/RichardBenear/Model-Gc/main/RESEARCH_CATALOG.csv"
CACHE = ROOT / ".cache" / "Model-Gc_RESEARCH_CATALOG.csv"


def read_csv(text):
    return list(csv.DictReader(io.StringIO(text.lstrip("\ufeff"))))


def local_rows():
    return read_csv(INDEX.read_text(encoding="utf-8"))


def modelgc_rows():
    candidates = []
    if os.environ.get("PV_MODELGC_PATH"):
        candidates.append(Path(os.environ["PV_MODELGC_PATH"]))
    candidates += [ROOT.parent / "Model-Gc", ROOT.parent / "model-gc"]
    for c in candidates:
        f = c / "RESEARCH_CATALOG.csv"
        if f.is_file():
            return read_csv(f.read_text(encoding="utf-8-sig")), str(f)
    try:
        with urllib.request.urlopen(MODELGC_URL, timeout=30) as r:
            text = r.read().decode("utf-8-sig")
        CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_text(text, encoding="utf-8")
        return read_csv(text), MODELGC_URL
    except Exception as e:  # offline: fall back to the last download
        if CACHE.is_file():
            return read_csv(CACHE.read_text(encoding="utf-8")), f"{CACHE} (cached; download failed: {e})"
        return [], f"unavailable ({e})"


def normalize(s):
    return re.sub("relabel(l?)ing", "relabelling", s.casefold()).replace("-", " ")


def matches(row, terms):
    blob = normalize(" ".join(v or "" for v in row.values()))
    return all(re.search(r"\b" + re.escape(normalize(t)), blob) for t in terms)


def search(terms, include_modelgc=True):
    hits = []
    for r in local_rows():
        if matches(r, terms):
            hits.append(("PV", r["id"], r["status"], r["title"] or r["question"], r["report"]))
    if include_modelgc:
        rows, source = modelgc_rows()
        print(f"[Model-Gc catalog: {source}]")
        for r in rows:
            if matches(r, terms):
                hits.append(("Model-Gc", r["id"], r.get("status", ""),
                             r.get("title") or r.get("question") or r.get("finding", ""), r.get("report", "")))
        hits.extend(search_archives(terms, matches))
    for repo, rid, status, title, report in hits:
        print(f"{repo:<9} {rid:<20} {status[:22]:<22} {title[:90]}")
        print(f"{'':<9} {'':<20} {report}")
    return hits


def check():
    problems = []
    header = INDEX.read_text(encoding="utf-8").splitlines()[0].lstrip("\ufeff").split(",")
    if header != FIELDS:
        problems.append(f"index.csv header must be {','.join(FIELDS)}")
    rows = local_rows()
    ids = [r["id"] for r in rows]
    for rid in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"duplicate id {rid}")
    for r in rows:
        if not re.fullmatch(r"PV\d{3}[A-Za-z0-9_-]*", r["id"] or ""):
            problems.append(f"bad id {r['id']!r} (use PV###, optionally a stage suffix)")
        if r["report"] and not (ROOT / r["report"]).exists():
            problems.append(f"{r['id']}: report link {r['report']} not found")
        if not r["status"]:
            problems.append(f"{r['id']}: empty status")
    results = ROOT / "results"
    for d in sorted(p for p in results.iterdir() if p.is_dir()) if results.is_dir() else []:
        if not any(i == d.name or i.startswith(d.name) for i in ids):
            problems.append(f"results/{d.name} has no catalog row")
    return problems


def main(argv):
    if argv == ["--sync-history"]:
        return sync()
    if len(argv) >= 2 and argv[0] == "--search":
        terms = [t for t in argv[1:] if t != "--local"]
        if not terms or not all(t.strip() for t in terms):
            print("Provide at least one nonempty search term.")
            return 2
        search(terms, include_modelgc="--local" not in argv)
        return 0
    if argv and argv[0] == "--check":
        problems = check()
        for p in problems:
            print("CATALOG:", p)
        print(f"{len(local_rows())} rows, {len(problems)} problems")
        return 1 if problems else 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
