"""Check changed/new files in the repo clone: relative links resolve, no en/em dashes in new text, owner mentions."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

repo = Path(sys.argv[1])
st = subprocess.run(["git", "status", "--porcelain", "-uall"], cwd=repo, capture_output=True, text=True).stdout.splitlines()
files = [repo / l[3:].strip().strip('"') for l in st if l[3:].strip()]
md_like = [f for f in files if f.suffix in (".md", ".html", ".py") and f.exists()]
link_re = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)|href=\"([^\"]+)\"")
bad_links, dash_hits, owner_hits = [], [], []
for f in md_like:
    t = f.read_text(encoding="utf-8", errors="replace")
    rel = f.relative_to(repo).as_posix()
    if f.suffix in (".md", ".html") and "/sources/" not in rel and "/data/" not in rel:
        for m in link_re.finditer(t):
            target = m.group(1) or m.group(2)
            if re.match(r"^(https?:|mailto:|#|tel:)", target) or "<" in target:
                continue
            p = (f.parent / unquote(target.split("#")[0])).resolve()
            if not p.exists():
                bad_links.append(f"{rel} -> {target}")
    new_text = t
    if not st or rel.startswith(("Strategy/", "Operations/", "Automations/")) or rel.startswith("docs/claude_memory/repo-folders"):
        if "/sources/" not in rel:
            for ch in ("–", "—"):
                if ch in new_text:
                    dash_hits.append(f"{rel}: {new_text.count(ch)}x {repr(ch)}")
    for m in re.finditer(r"<owner>", t):
        line = t[: m.start()].count("\n") + 1
        owner_hits.append(f"{rel}:{line}")
print("changed/new files:", len(files))
print("broken relative links:", bad_links or "none")
print("en/em dashes in new files:", dash_hits or "none")
print("owner name mentions in changed files:", owner_hits or "none")
