import json
RUN = r"<repo>/channels/nukeit/research/topic_finder/2026-11-14/candidates.json"
d = json.load(open(RUN, encoding="utf-8"))
C = {c["id"]: c for c in d["candidates"]}
S = {s["id"]: s for s in d["sources"]}
# Step 4: OPEN GAP now needs both searches (review round 2); Tata's numbers give HOT
t4 = C["T4"]["saturation"]
t4["verdict"] = "HOT"
t4["why"] = ("Only 3 Tamil long videos in the main search (best 27,162 views), but 5 this year with 2 over 1 lakh; "
             "none follows a Tata rupee to the trusts and the Tamil Nadu government's Titan share [S15]")
# A12: primary sources read on 15 Nov 2026
S["S43"].update(title="About us: 66% of Tata Sons is owned by trusts (Tata group's own page, read 15 Nov 2026)",
                publisher="Tata group, tata.com (primary)", date="2026-11-15", url="https://www.tata.com/about-us")
S["S21"].update(title=("PVR INOX Q2 FY27 earnings call transcript, 28 Oct 2026: average ticket price ₹298 and food and "
                       "beverage spend per head ₹153, both up 14% on a year (read 15 Nov 2026)"))
# Plain words on the card face (review round 2, issue 11)
C["T1"]["value"]["careful"] = "The stake size is not public, and sales figures need company filings; we never guess either."
C["T2"]["scope"]["script_scope"] = "One ticket and one snack bill, rupee by rupee; 10+ company numbers; flip: snacks keep ₹78 in ₹100; 5 chapters."
C["T3"]["value"]["careful"] = "The cap is only a plan; the 45% includes extras and loan companies; we say both and give no advice."
C["T4"]["value"]["careful"] = "The Tamil Nadu government's 27.88% of Titan is from one report; we check Titan's filing and take no side."
C["T4"]["scope"]["script_scope"] = "One Tata salt packet to the trusts; 10+ company numbers; twist: Tamil Nadu owns part of Titan; 5 chapters."
C["T6"]["scope"]["script_scope"] = "TVS empire map, firm by firm; 10+ company numbers; twist: one family, many bills; 5 chapters."
C["T7"]["scope"]["script_scope"] = "One ₹299 recharge split 6 ways; company and government numbers; flip: the state's share; 4 chapters."
for c in C.values():
    assert len(c["scope"]["script_scope"]) <= 110, (c["id"], len(c["scope"]["script_scope"]))
d["formats"] = "both"
note = ("15 Nov 2026, review round 2: Tata saturation is HOT (OPEN GAP now needs 3 or fewer Tamil videos in both searches); "
        "S43 is now Tata's own page (66% owned by trusts) and S21 the read Q2 transcript (₹298, ₹153); card-face jargon "
        "replaced (company filings, Tamil Nadu government, loan companies); formats both.")
if note not in d["fix_notes"]:
    d["fix_notes"].append(note)
json.dump(d, open(RUN, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok")
