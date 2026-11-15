"""Audit: is any local work file missing from the GitHub copy? Compares by path (text files were cleaned, so hashes differ).

usage: python -X utf8 audit_left_behind.py <fresh clone> <scratchpad> <session folder> <memory folder> <content folder>
"""
import hashlib
import os
import sys
from pathlib import Path

CLONE, SCRATCH, SESSION, MEMORY, CONTENT = (Path(a) for a in sys.argv[1:6])
ARCH = CLONE / "Strategy" / "nukeit" / "2026-11-14_topic-finder-research" / "work_archive"
SKIP = {"__pycache__", ".git", "node_modules", "Default", "Crashpad", "GrShaderCache", "ShaderCache",
        "GraphiteDawnCache", "component_crx_cache", "Cache", "Code Cache", "prof", "cache"}
missing = []


def walk(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if not (d in SKIP or "profile" in d.lower()
                                          or os.path.exists(os.path.join(dp, d, "Local State")))]
        for fn in fns:
            p = Path(dp) / fn
            if fn.endswith(".pyc") or p.stat().st_size == 0:
                continue
            yield p


def sha(p):
    return hashlib.sha1(p.read_bytes()).hexdigest()


checked = 0
for name in ("topic_finder", "tools", "reports", "b2work", "b3work", "labelwork_b1", "founder_docs", "live"):
    for p in walk(SCRATCH / name):
        checked += 1
        if not (ARCH / "scratch" / name / p.relative_to(SCRATCH / name)).is_file():
            missing.append(str(p.relative_to(SCRATCH)))
for p in (SESSION / "workflows" / "scripts").glob("*.js"):
    checked += 1
    if not (ARCH / "session" / "workflow_scripts" / p.name).is_file():
        missing.append("workflow script " + p.name)
n_agents = len(list((SESSION / "subagents").glob("agent-*.jsonl"))) + len(list((SESSION / "subagents" / "workflows").glob("wf_*/agent-*.jsonl")))
n_md = len(list((ARCH / "session" / "agent_chats").rglob("*.md")))
checked += n_agents
if n_md < n_agents:
    missing.append(f"agent chats: {n_agents} transcripts, {n_md} markdown copies")
n_wf = len(list((SESSION / "subagents" / "workflows").glob("wf_*")))
checked += n_wf
if len(list((ARCH / "session" / "workflow_results").glob("*.json"))) < n_wf:
    missing.append("workflow results")
for p in walk(SESSION / "tool-results"):
    checked += 1
    if not (ARCH / "session" / "tool_results" / p.relative_to(SESSION / "tool-results")).is_file():
        missing.append("tool result " + p.name)
for p in MEMORY.glob("*.md"):
    checked += 1
    q = CLONE / "docs" / "claude_memory" / p.name
    if not q.is_file() or q.read_text(encoding="utf-8").replace("\r\n", "\n") != p.read_text(encoding="utf-8").replace("\r\n", "\n"):
        missing.append("memory " + p.name + (" (different)" if q.is_file() else ""))
clone_hashes = {sha(p) for p in walk(CLONE) if p.suffix.lower() in {".html", ".zip", ".pdf", ".png", ".jpg", ".md"}}
for p in walk(CONTENT):
    checked += 1
    if p.suffix.lower() == ".html":
        q = p.read_text(encoding="utf-8").replace("\r\n", "\n")
        same = any(x.read_text(encoding="utf-8").replace("\r\n", "\n") == q for x in CLONE.rglob(p.name)) or \
            any(x.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n") == q
                for x in (CLONE / "channels" / "nukeit" / "briefs").rglob("*.html")) or \
            any(x.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n") == q
                for x in (CLONE / "Strategy" / "nukeit").rglob("*.html"))
        if not same:
            missing.append("Content " + p.name)
    elif sha(p) not in clone_hashes:
        missing.append("Content " + p.name)
print(f"checked {checked} local items")
print(f"missing from GitHub: {len(missing)}")
for m in missing[:60]:
    print("  -", m)
