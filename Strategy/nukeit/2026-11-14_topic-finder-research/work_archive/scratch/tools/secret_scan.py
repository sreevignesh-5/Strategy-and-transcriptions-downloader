"""Scan a folder for secrets and private details before a push. Prints each hit with a short context."""
import os
import re
import sys
from collections import Counter

ROOT = sys.argv[1]
PATS = {
    "anthropic key": r"sk-ant-[A-Za-z0-9_-]{10,}",
    "openai key": r"\bsk-[A-Za-z0-9]{32,}",
    "google key": r"AIza[0-9A-Za-z_-]{30,}",
    "github token": r"\b(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}",
    "apify token": r"apify_api_[A-Za-z0-9]{20,}",
    "slack token": r"\bxox[abpr]-[A-Za-z0-9-]{10,}",
    "bearer": r"Bearer\s+[A-Za-z0-9._-]{20,}",
    "private key": r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY",
    "cookie value": r"(?i)\b(?:SAPISID|__Secure-[0-9A-Za-z]+|sessionid|csrftoken)\s*[=:]\s*[\"']?[A-Za-z0-9%_-]{8,}",
    "password field": r"(?i)\"?password\"?\s*[:=]\s*\"[^\"]{4,}\"",
    "user email": r"<email-user>@[A-Za-z0-9.]+",
    "private path": r"(?i)<user>|<user>|AppData[/\\]+Local[/\\]+Temp",
    "owner name": r"(?i)<owner>",
    "any email": r"\b[A-Za-z0-9._%+-]+@(?!example\.)[A-Za-z0-9.-]+\.(?:com|in|io|org|net|co)\b",
}
TEXT = (".md", ".txt", ".json", ".jsonl", ".csv", ".tsv", ".py", ".js", ".html", ".htm", ".log", ".xml", ".yaml", ".yml")
hits = Counter()
shown = Counter()
for dp, dns, fns in os.walk(ROOT):
    for fn in fns:
        if not fn.lower().endswith(TEXT):
            continue
        p = os.path.join(dp, fn)
        try:
            t = open(p, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for name, rx in PATS.items():
            for m in re.finditer(rx, t):
                hits[name] += 1
                if shown[name] < 6:
                    shown[name] += 1
                    ctx = t[max(0, m.start() - 50):m.end() + 30].replace("\n", " ")
                    print(f"[{name}] {p[len(ROOT):][-70:]} :: {ctx[:170]}")
print("TOTALS:", dict(hits))
