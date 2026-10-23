"""Save readable copies of this project's Claude Code chats into archive/chats/ (run before every push).

usage:
  python tools/export_chat.py                      # chats of the folder this repo is opened in
  python tools/export_chat.py --sessions-dir <dir> # a specific ~/.claude/projects/<slug> folder

Claude Code stores each chat as ~/.claude/projects/<slug>/<session-id>.jsonl, where <slug> is the opened
folder's full path with every character that is not a letter or digit replaced by '-'.
Each chat becomes archive/chats/chat_<first-date>_<session-id-8>.md (user + Claude text only, no tool output).
Existing named copies (01_..., 02_..., 03_...) are left alone; a session listed in KNOWN is written to that name.
"""
import argparse
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "archive" / "chats"
KNOWN = {  # session id -> fixed file name for the first 3 chats
    "aa4d0edc-e2b1-4609-8e55-32f9036a307b": "01_thinkschool_chat_2026-10-01_to_10-08.md",
    "ff8235d6-0191-4baa-8929-7d0486ab8b31": "02_nukeit_chat_2026-10-01_to_10-20.md",
    "29da89a2-26a4-49ff-a15b-5d90a56e7049": "03_nukeit_chat_2026-10-20_to_10-21.md",
}
SKIP = ("<system-reminder", "<task-notification", "<command-", "<local-command", "[Request interrupted")


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def export(jsonl):
    msgs, first, last = [], None, None
    for line in jsonl.open(encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        m = d.get("message")
        if not isinstance(m, dict) or m.get("role") not in ("user", "assistant") or d.get("isSidechain"):
            continue
        t = text_of(m.get("content")).strip()
        if not t or t.startswith(SKIP) or "Base directory for this skill" in t[:200]:
            continue
        ts = d.get("timestamp")
        if ts:
            first, last = first or ts, ts
        who = "You" if m["role"] == "user" else "Claude"
        if msgs and msgs[-1][0] == who == "Claude":
            msgs[-1] = (who, msgs[-1][1] + "\n\n" + t)
        else:
            msgs.append((who, t))
    if not msgs:
        return None
    sid = jsonl.stem
    name = KNOWN.get(sid) or f"chat_{str(first)[:10]}_{sid[:8]}.md"
    body = [f"# Chat {sid[:8]}", "",
            f"*Readable copy: your messages and Claude's replies only. {len(msgs)} messages, "
            f"{str(first)[:10]} to {str(last)[:10]} (UTC). Session `{sid}`.*", ""]
    for who, t in msgs:
        body += ["---", "", f"**{who}:**", "", t, ""]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text("\n".join(body), encoding="utf-8")
    return name, len(msgs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sessions-dir", help="~/.claude/projects/<slug> folder (default: derived from the repo path)")
    a = ap.parse_args()
    d = Path(a.sessions_dir) if a.sessions_dir else Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(REPO))
    if not d.is_dir():
        raise SystemExit(f"No chat folder found at {d}. Pass --sessions-dir.")
    for f in sorted(d.glob("*.jsonl")):
        r = export(f)
        if r:
            print("saved", r[0], f"({r[1]} messages)")


if __name__ == "__main__":
    main()
