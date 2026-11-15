"""Idempotent exact-text patches (a retry skips what is already applied)."""
import sys
SK = r"<repo>/.claude/skills/nukeit-topic-finder"
R = r"<repo>"


def patch(path, old, new, label=""):
    with open(path, encoding="utf-8", newline="") as f:
        s = f.read()
    crlf = "\r\n" in s
    if crlf:
        s = s.replace("\r\n", "\n")
    if old not in s:
        if new in s:
            print(f"  skip (already applied): {label or old[:60]!r}")
            return
        sys.exit(f"NOT FOUND in {path}: {label or old[:80]!r}")
    if s.count(old) != 1:
        sys.exit(f"AMBIGUOUS ({s.count(old)}x) in {path}: {label or old[:80]!r}")
    s = s.replace(old, new)
    if crlf:
        s = s.replace("\n", "\r\n")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print(f"  ok: {label or old[:60]!r}")
