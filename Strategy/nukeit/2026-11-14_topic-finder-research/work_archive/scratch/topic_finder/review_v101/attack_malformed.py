import copy, json, sys
K = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, K + "/scripts")
import score_topics as st, tf_model as tm
doc = json.load(open(K + "/assets/candidates_example.json", encoding="utf-8"))
T = "Murdoch Now Owns A2B"
def mk(f):
    d = copy.deepcopy(doc); c = d["candidates"][0]; c["title"] = T; f(d, c); return d
cases = {
 "value str": lambda d, c: c.__setitem__("value", "closed"),
 "value list": lambda d, c: c.__setitem__("value", ["closed"]),
 "value None": lambda d, c: c.__setitem__("value", None),
 "careful int": lambda d, c: c["value"].__setitem__("careful", 5),
 "careful list": lambda d, c: c["value"].__setitem__("careful", ["The deal closed"]),
 "careful dict": lambda d, c: c["value"].__setitem__("careful", {"x": "closed"}),
 "drivers list": lambda d, c: c.__setitem__("drivers", [{"why": "now owns"}]),
 "drivers str": lambda d, c: c.__setitem__("drivers", "now owns"),
 "driver why int": lambda d, c: c["drivers"]["D1"].__setitem__("why", 3),
 "driver not dict": lambda d, c: c["drivers"].__setitem__("D1", "now owns"),
 "fit str": lambda d, c: c.__setitem__("fit", "now owns"),
 "five_q list": lambda d, c: c["fit"].__setitem__("five_questions", [1, 2]),
 "scope None": lambda d, c: c.__setitem__("scope", None),
 "why_it_works str": lambda d, c: c["value"].__setitem__("why_it_works", "Murdoch now owns it"),
 "why_it_works mixed": lambda d, c: c["value"].__setitem__("why_it_works", [None, 3, {"a": 1}, "now owns"]),
 "missing keys": lambda d, c: [c.pop(k) for k in list(c) if k != "title"],
 "title int": lambda d, c: c.__setitem__("title", 5),
 "id missing": lambda d, c: c.pop("id"),
 "id None": lambda d, c: c.__setitem__("id", None),
 "candidates dict": lambda d, c: d.__setitem__("candidates", {"T1": c}),
 "candidates str": lambda d, c: d.__setitem__("candidates", "now owns"),
 "candidates None": lambda d, c: d.__setitem__("candidates", None),
 "candidate is list": lambda d, c: d.__setitem__("candidates", [[c]]),
 "candidates int": lambda d, c: d.__setitem__("candidates", 5),
}
for name, f in cases.items():
    try:
        r = st.stage_problems(mk(f)); print("ok   ", name, len(r), r[0][:70] if r else "")
    except Exception as e:
        print("CRASH", name, type(e).__name__, e)
for top in ([], "x", None, 5):
    try: print("ok    doc", repr(top), st.stage_problems(top))
    except Exception as e: print("CRASH doc", repr(top), type(e).__name__, e)
# the full pipeline errs line on malformed doc
for name in ("candidates int", "value str", "drivers list"):
    d = mk(cases[name])
    try:
        errs = tm.validate_candidates(d) + st.text_problems(d) + st.stage_problems(d); print("pipeline ok", name, len(errs))
    except Exception as e: print("pipeline CRASH", name, type(e).__name__, e)
