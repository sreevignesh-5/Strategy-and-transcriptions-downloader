"""Copy every local work file of the topic-finder build into the repo, with private paths cleaned.

usage: python -X utf8 archive_all.py <repo> <scratchpad> <session folder> <content folder>
Writes <repo>/Strategy/nukeit/2026-11-14_topic-finder-research/work_archive/ and prints a report.
Skips only browser profile data, Python caches, repo clones and empty files.
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

REPO, SCRATCH, SESSION, CONTENT = (Path(a) for a in sys.argv[1:5])
DEST = REPO / "Strategy" / "nukeit" / "2026-11-14_topic-finder-research" / "work_archive"

BS = chr(92)
SEP = "[/" + BS + BS + "]+"
HOME = "C:" + SEP + "Users" + SEP + "(?:<user>|<user>)"
TMP = HOME + SEP + "AppData" + SEP + "Local" + SEP + "Temp" + SEP + "claude" + SEP + "[0-9a-f]+" + SEP + "[0-9a-f-]+" + SEP + "scratchpad"
PATS = [
    (re.compile(TMP + SEP + "topic_finder", re.I), "<work folder>"),
    (re.compile(TMP + SEP + "repo", re.I), "<repo>"),
    (re.compile(TMP, re.I), "<scratch folder>"),
    (re.compile(HOME + SEP + BS + ".claude" + SEP + "projects" + SEP + "[^" + BS + "s\"'`)" + BS + "]]+", re.I), "<claude session folder>"),
    (re.compile(HOME, re.I), "<home>"),
    (re.compile("/c/Users/(?:<user>|<user>)", re.I), "<home>"),
    (re.compile("<user>|<user>", re.I), "<user>"),
    (re.compile(r"<email-user>@[A-Za-z0-9.]+"), "<email>"),
    (re.compile("<owner>", re.I), "<owner>"),
]
TEXT = {".md", ".txt", ".json", ".jsonl", ".csv", ".tsv", ".py", ".js", ".html", ".htm", ".log", ".xml", ".yaml",
        ".yml", ".srt", ".vtt", ".css", ".svg", ".out", ".err", ".ps1", ".sh", ".bat", ".ini", ".cfg", ".toml", ""}
SKIP_NAMES = {"__pycache__", ".git", "node_modules", "Default", "Crashpad", "GrShaderCache", "ShaderCache",
              "GraphiteDawnCache", "component_crx_cache", "Cache", "Code Cache", "prof", "cache"}
MAX_BYTES = 45_000_000
report = {"copied": 0, "bytes": 0, "cleaned": 0, "skipped_big": [], "skipped_dirs": set()}


def skip_dir(parent, name):
    low = name.lower()
    if name in SKIP_NAMES or "profile" in low or os.path.exists(os.path.join(parent, name, "Local State")):
        report["skipped_dirs"].add(os.path.join(parent, name)[-90:])
        return True
    return False


def clean(t):
    for rx, rep in PATS:
        t = rx.sub(rep, t)
    return t


def put(src, dst):
    size = src.stat().st_size
    if size == 0:
        return
    if size > MAX_BYTES:
        report["skipped_big"].append((str(src)[-90:], size))
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() in TEXT:
        try:
            t = src.read_text(encoding="utf-8")
            c = clean(t)
            dst.write_text(c, encoding="utf-8", newline="")
            report["cleaned"] += c != t
        except UnicodeDecodeError:
            shutil.copy2(src, dst)
    else:
        shutil.copy2(src, dst)
    report["copied"] += 1
    report["bytes"] += size


def copy_tree(src, dst):
    for dp, dns, fns in os.walk(src):
        dns[:] = [d for d in dns if not skip_dir(dp, d)]
        for fn in fns:
            if fn.endswith(".pyc"):
                continue
            p = Path(dp) / fn
            put(p, dst / p.relative_to(src))


# 1. The scratch work folders (repo clones are left out: the repo is the master)
for name in ("topic_finder", "tools", "reports", "b2work", "b3work", "labelwork_b1", "founder_docs", "live"):
    if (SCRATCH / name).exists():
        copy_tree(SCRATCH / name, DEST / "scratch" / name)

# 2. Workflow scripts and each workflow's agent results
for p in sorted((SESSION / "workflows" / "scripts").glob("*.js")):
    put(p, DEST / "session" / "workflow_scripts" / p.name)
names = {p.stem.rsplit("-wf_", 1)[-1]: p.stem for p in (SESSION / "workflows" / "scripts").glob("*.js")}
for wf in sorted((SESSION / "subagents" / "workflows").glob("wf_*")):
    j = wf / "journal.jsonl"
    if j.is_file():
        rows = []
        for line in j.open(encoding="utf-8"):
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if d.get("type") == "result":
                rows.append({"key": d.get("key"), "agentId": d.get("agentId"), "result": d.get("result")})
        label = names.get(wf.name[3:], wf.name)
        out = DEST / "session" / "workflow_results" / f"{label}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(clean(json.dumps(rows, ensure_ascii=False, indent=1)), encoding="utf-8", newline="\n")
        report["copied"] += 1


# 3. Every agent's chat, as readable markdown (prompt, Claude's text, one line per tool call; tool output left out)
def text_of(content):
    if isinstance(content, str):
        return content
    out = []
    for b in content or []:
        if not isinstance(b, dict):
            continue
        if b.get("type") == "text":
            out.append(b.get("text", ""))
        elif b.get("type") == "tool_use":
            inp = json.dumps(b.get("input", {}), ensure_ascii=False)
            out.append(f"`[tool: {b.get('name')}] {inp[:400]}{' ...' if len(inp) > 400 else ''}`")
    return "\n\n".join(x for x in out if x.strip())


def export_agent(jsonl, dst, title):
    parts = [f"# {title}\n", f"Agent transcript `{jsonl.stem}` (prompt, Claude's text and tool calls; tool output left out).\n"]
    for line in jsonl.open(encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        m = d.get("message") or {}
        role = m.get("role") or d.get("type")
        content = m.get("content")
        if role == "user":
            if isinstance(content, list) and all(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
                continue
            t = text_of(content)
            if t.strip():
                parts.append(f"## Prompt\n\n{t}\n")
        elif role == "assistant":
            t = text_of(content)
            if t.strip():
                parts.append(f"## Claude\n\n{t}\n")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(clean("\n".join(parts)), encoding="utf-8", newline="\n")
    report["copied"] += 1


for p in sorted((SESSION / "subagents").glob("agent-*.jsonl")):
    export_agent(p, DEST / "session" / "agent_chats" / "single_agents" / f"{p.stem}.md", "Single agent")
for wf in sorted((SESSION / "subagents" / "workflows").glob("wf_*")):
    label = names.get(wf.name[3:], wf.name)
    for p in sorted(wf.glob("agent-*.jsonl")):
        export_agent(p, DEST / "session" / "agent_chats" / label / f"{p.stem}.md", f"Workflow {label}")

# 4. Saved tool results: claude.ai page copies, text outputs, screenshots, and the PDFs the web tool saved
copy_tree(SESSION / "tool-results", DEST / "session" / "tool_results")

# 5. The latest claude.ai upload zip from the Content folder
z = CONTENT / "nukeit-topic-finder.zip"
if z.is_file():
    put(z, REPO / "deliverables" / "nukeit-topic-finder_claude_ai_upload_v1.0.2.zip")

print(f"copied {report['copied']} files, {report['bytes'] / 1e6:.1f} MB read; {report['cleaned']} text files had private paths cleaned")
print("skipped as too big:", report["skipped_big"])
print("skipped browser/cache dirs:", len(report["skipped_dirs"]))
