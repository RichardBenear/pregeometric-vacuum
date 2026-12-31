"""Search local Markdown archives without publishing their contents."""
import os
from pathlib import Path
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = {
    "ModelG": ("PV_MODELG_PATH", "edab7d47b754c26e4a77af165a8b68fd9d21f51f"),
    "StochasticVacuum": ("PV_STOCHASTICVACUUM_PATH", "2161211ccc9d8427af98ebeefcabf7f379b83a37"),
}


def folder(name):
    env, _ = ARCHIVES[name]
    if os.environ.get(env):
        return Path(os.environ[env])
    sibling = ROOT.parent / name
    return sibling if (sibling / ".git").exists() else ROOT / ".cache" / name


def sync():
    """Populate missing caches only. Never modify an existing checkout."""
    failed = False
    for name, (env, commit) in ARCHIVES.items():
        path = folder(name)
        try:
            if not path.exists() and not os.environ.get(env):
                url = f"https://github.com/RichardBenear/{name}.git"
                subprocess.run(["git", "clone", "--depth=1", "--filter=blob:none",
                                "--no-checkout", url, str(path)], check=True)
                if revision(path) != commit:
                    raise ValueError(f"expected {commit}, verify archive revision before indexing")
                subprocess.run(["git", "sparse-checkout", "set", "--no-cone", "*.md"],
                               cwd=path, check=True)
                subprocess.run(["git", "checkout", "--quiet", "HEAD"], cwd=path, check=True)
            files, rev = documents(path)
            print(f"{name}: {len(files)} Markdown files at {rev}")
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            print(f"{name} unavailable: {exc}")
            failed = True
    return int(failed)


def revision(path):
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=path, text=True).strip()


def documents(path):
    if not (path / ".git").exists():
        raise ValueError("no checkout")
    rev = revision(path)
    data = subprocess.check_output(["git", "ls-tree", "-rz", "--name-only", "HEAD"], cwd=path)
    files = [f for f in data.decode("utf-8").split("\0") if f.lower().endswith(".md")]
    if not files or any(not (path / f).is_file() or (path / f).is_symlink() for f in files):
        raise ValueError("incomplete Markdown checkout")
    return files, rev


def search_archives(terms, matches):
    hits = []
    for name, (env, pinned) in ARCHIVES.items():
        path = folder(name)
        try:
            files, rev = documents(path)
            warning = "" if rev == pinned else " (differs from lineage pin)"
            found = []
            for f in files:
                text = (path / f).read_text(encoding="utf-8-sig", errors="replace")
                if matches({"path": f.replace("_", " "), "text": text}, terms):
                    title = next((line.strip("# ") for line in text.splitlines() if line.startswith("# ")), f)
                    link = f"https://github.com/RichardBenear/{name}/blob/{rev}/{quote(f)}"
                    found.append((name, f, "archive document", title, link))
            print(f"[{name}: {len(files)} Markdown files, working tree at {rev[:8]}{warning}]")
            hits.extend(found)
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            print(f"[{name} NOT SEARCHED: {exc}. Set {env} or run --sync-history.]")
    return hits
