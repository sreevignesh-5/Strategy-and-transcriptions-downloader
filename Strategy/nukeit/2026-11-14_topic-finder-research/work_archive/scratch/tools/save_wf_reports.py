"""Save each finished agent's full report from a workflow journal to a markdown file.
usage: python -X utf8 save_wf_reports.py <journal.jsonl> <out_dir> label=filename.md [label=filename.md ...]
Only labels with a result are written; existing files are overwritten only when the new text is non-empty."""
import json
import sys
from pathlib import Path

journal, out = Path(sys.argv[1]), Path(sys.argv[2])
wanted = dict(a.split("=", 1) for a in sys.argv[3:])
out.mkdir(parents=True, exist_ok=True)
label_of, results, failed = {}, {}, set()
for line in journal.read_text(encoding="utf-8").splitlines():
    try:
        j = json.loads(line)
    except Exception:
        continue
    if j.get("type") == "started":
        label_of[j.get("agentId")] = j.get("label")
    elif j.get("type") == "result" and isinstance(j.get("result"), str):
        results[label_of.get(j.get("agentId"))] = j["result"]
    elif j.get("type") == "failed":
        failed.add(label_of.get(j.get("agentId")))
for label, fn in wanted.items():
    t = results.get(label, "")
    if t.strip():
        (out / fn).write_text(t, encoding="utf-8", newline="\n")
        print(f"saved {fn}: {len(t)} chars")
    else:
        print(f"no result for '{label}'" + (" (failed)" if label in failed else ""))
