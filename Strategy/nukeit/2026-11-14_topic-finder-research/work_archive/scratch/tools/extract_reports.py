"""Pull each research agent's final hand-back report out of its JSONL transcript into a markdown file.
Prints only file names and sizes (never the content)."""
import json
import sys
from pathlib import Path

tasks_dir = Path(sys.argv[1])
out_dir = Path(sys.argv[2])
out_dir.mkdir(parents=True, exist_ok=True)
agents = {
    "ab15ba156809ed12a": "02_tamil_competitors.md",
    "a35a7d30e82132110": "03_english_competitors.md",
    "abe73ef8e32c60152": "04_strategists.md",
    "ace6ab62516825c7c": "05_market.md",
    "a53b61b95aa8348d4": "01_nukeit_diagnosis.md",
}


def find_report(path):
    best = None
    for line in path.open(encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = d.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            if "handback" not in str(block.get("name", "")).lower():
                continue
            inp = block.get("input") or {}
            # take the longest string field of the hand-back input
            texts = [v for v in inp.values() if isinstance(v, str)]
            if texts:
                t = max(texts, key=len)
                if best is None or len(t) > len(best):
                    best = t
    return best


for aid, name in agents.items():
    p = tasks_dir / f"agent-{aid}.jsonl"
    if not p.exists():
        print(name, "MISSING transcript")
        continue
    rep = find_report(p)
    if not rep:
        print(name, "NO hand-back found")
        continue
    (out_dir / name).write_text(rep, encoding="utf-8")
    print(name, len(rep), "chars")
