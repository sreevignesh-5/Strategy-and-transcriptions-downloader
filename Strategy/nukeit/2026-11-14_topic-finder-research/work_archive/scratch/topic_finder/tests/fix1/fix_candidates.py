"""Review round 1 fixes to today's candidates.json (14 Nov 2026 run):
- saturation numbers, verdicts and search-source titles from the re-counted supply.json (English channels shown in
  Tamil left out, Tamil-script aliases added; same cached search rows, no new YouTube calls)
- theatre (T2): the curiosity point said 'popcorn ₹153' but ₹153 is food spend per viewer; the 'food pays, not films'
  flip is not supported in rupees per viewer (tickets about ₹165 after film hire against snacks about ₹121 after raw
  cost, from S18 and S17), only per rupee (snacks keep about ₹78 of ₹100, tickets about ₹56). Title, curiosity point,
  D1 and scope now say the per-rupee truth.
- Tata (T4): the 66% is of Tata Sons, not 'Tata'; the title and D6 now say Tata Sons.
- 'N turns' in the scope lines becomes 'N twists' (plain words)."""
import json
import re
from pathlib import Path

RUN = Path(r"<repo>/channels/nukeit/research/topic_finder/2026-11-14")
doc = json.loads((RUN / "candidates.json").read_text(encoding="utf-8"))
sup = {c["id"]: c for c in json.loads((RUN / "supply.json").read_text(encoding="utf-8"))["checks"]}
by = {c["id"]: c for c in doc["candidates"]}
src = {s["id"]: s for s in doc["sources"]}

# candidate id -> (supply id, search source id)
MAP = {"T1": ("T1", "S11"), "T2": ("T5", "S13"), "T3": ("T4", "S14"), "T4": ("T6", "S15"), "T5": ("T2", "S44"), "T6": ("T3", "S16")}
for cid, (sid, srcid) in MAP.items():
    c, s = by[cid], sup[sid]
    sat = c["saturation"]
    sat["verdict"] = s["verdict"]
    sat["numbers"] = s["numbers"]
    sat["angle_overlap_max"] = s["angle_overlap_max"]
    r, y = s["numbers"]["relevance"], s["numbers"]["this_year"]
    src[srcid]["title"] = (f"YouTube search '{s['query']}': {r['n_tamil']} Tamil long videos (median {r['median_views_tamil']:,} "
                           f"views); this year {y['n_tamil']} (median {y['median_views_tamil']:,}; {y['n_tamil_100k']} over 1 lakh). "
                           "Recounted 15 Nov 2026 from the same search results, leaving out English channels shown in Tamil")

by["T4"]["saturation"]["why"] = ("Only 3 Tamil long videos on Tata's owners (best 27,162 views); none follows a Tata rupee "
                                 "to the trusts and TIDCO [S15]")
by["T6"]["saturation"]["why"] = by["T6"]["saturation"]["why"].replace("10 Tamil videos over 1 lakh this year",
                                                                      "9 Tamil videos over 1 lakh this year")

t2 = by["T2"]
t2["title"] = "Why Your Theatre Loves Your Popcorn More Than Your Ticket | In Tamil"
t2["value"]["curiosity_point"] = "Ticket ₹298, and each viewer spends ₹153 on snacks. Which one really keeps the theatre alive?"
t2["drivers"]["D1"]["why"] = ("Ticket ₹298, snacks ₹153 a head: most guess the theatre earns on tickets; per rupee, snacks "
                              "earn far more")
t2["scope"]["script_scope"] = "One ticket and one snack bill, rupee by rupee; 10+ filed numbers; flip: snacks keep ₹78 in ₹100; 5 twists."

t4 = by["T4"]
t4["title"] = "Tata Is NOT Owned by a Billionaire. Charity Trusts Own 66% of Tata Sons | In Tamil"
t4["drivers"]["D6"]["why"] = "Provable flip: charity trusts, not a billionaire, own most of Tata Sons"

for c in doc["candidates"]:
    c["scope"]["script_scope"] = re.sub(r"\b(\d+) turns\b", r"\1 twists", c["scope"]["script_scope"])
    assert len(c["scope"]["script_scope"]) <= 110, (c["id"], len(c["scope"]["script_scope"]))
    assert len(c["title"]) <= 110 and len(c["value"]["curiosity_point"]) <= 110, c["id"]

doc["fix_notes"] = ("15 Nov 2026, review round 1: saturation recounted (English channels shown in Tamil left out, Tamil "
                    "aliases); T2 title, curiosity point, D1 and scope reworded to the per-rupee truth; T4 title says "
                    "Tata Sons; scope lines say twists")
(RUN / "candidates.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
for cid in MAP:
    print(cid, by[cid]["saturation"]["verdict"], by[cid]["title"][:70])
print(t2["scope"]["script_scope"], len(t2["scope"]["script_scope"]))
