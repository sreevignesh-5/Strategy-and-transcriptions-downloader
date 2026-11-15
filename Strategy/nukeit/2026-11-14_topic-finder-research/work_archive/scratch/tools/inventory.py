"""List local files that are not in the repo yet (by content hash), skipping browser profiles, caches and clones."""
import hashlib
import os
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(sys.argv[1])
ROOTS = [Path(p) for p in sys.argv[2:]]
SKIP_DIRS = {".git", "__pycache__", "repo", "fresh_check", "verify_clone", "node_modules", "cache"}


def skip_dir(name):
    n = name.lower()
    return name in SKIP_DIRS or "profile" in n or n.startswith("chrome") or n == "crashpad"


def h(p):
    d = hashlib.sha1()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            d.update(chunk)
    return d.hexdigest()


repo_hashes = set()
for dp, dns, fns in os.walk(REPO):
    dns[:] = [d for d in dns if d != ".git"]
    for fn in fns:
        try:
            repo_hashes.add(h(os.path.join(dp, fn)))
        except OSError:
            pass

missing = defaultdict(list)
for root in ROOTS:
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if not skip_dir(d)]
        for fn in fns:
            p = Path(dp) / fn
            try:
                if p.stat().st_size == 0:
                    continue
                if h(p) not in repo_hashes:
                    rel = p.relative_to(root.parent)
                    missing[str(rel.parts[0]) + "/" + (rel.parts[1] if len(rel.parts) > 2 else "")].append((p.stat().st_size, str(rel)))
            except OSError:
                pass

tot = 0
for k in sorted(missing):
    items = missing[k]
    s = sum(x for x, _ in items)
    tot += s
    big = max(items)
    print(f"{k:45} files {len(items):5}  {s / 1e6:8.2f} MB  largest {big[0] / 1e6:6.2f} MB {big[1][-60:]}")
print(f"TOTAL not in repo: {tot / 1e6:.1f} MB")
