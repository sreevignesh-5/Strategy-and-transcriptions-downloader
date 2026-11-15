"""Last fixes from the confirmation check (15 Nov 2026 run): T8 demand, T6 FD line and Careful, S7 title."""
import json
import shutil
import sys
from pathlib import Path

p = Path(sys.argv[1])
shutil.copy(p, p.with_name("candidates_before_confirm_fix.json.bak"))
d = json.loads(p.read_text(encoding="utf-8"))
c = {x["id"]: x for x in d["candidates"]}
s = {x["id"]: x for x in d["sources"]}

t8 = c["T8"]["demand"]
t8["evidence"] = [e for e in t8["evidence"] if e.get("kind") != "fresh_comments"]
t8["level"] = 1
t8["why"] = "One kind of ask: the audience themes on pack size and price rise"

w = c["T6"]["value"]["why_it_works"]
assert w[1] == "Loans tied to RBI's rate change at least every 3 months [S23][S38]", w[1]
assert w[2] == "Banks have not raised FD rates since [S37]", w[2]
w[1] = "Loans tied to RBI's rate change at least every 3 months [S23]"
w[2] = "Banks have been slow to raise FD rates (21 Oct) [S37]"
old = "Only loans tied to RBI's rate (EBLR) must reset this fast; we never guess the 4 Dec call [S38]."
assert c["T6"]["value"]["careful"] == old
c["T6"]["value"]["careful"] = "Only RBI-rate loans must reset in 3 months [S23]; a draft would widen it [S38]. We never guess 4 Dec."
assert len(c["T6"]["value"]["careful"]) <= 110

assert s["S7"]["title"].startswith("r/Chennai: Chennai hit Day Zero in 2019")
s["S7"]["title"] = "r/Chennai: a post worried about a weak monsoon and another Day Zero like 2019"

p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("ok: T8 demand 1; T6 why 2 and 3 and Careful; S7 title")
