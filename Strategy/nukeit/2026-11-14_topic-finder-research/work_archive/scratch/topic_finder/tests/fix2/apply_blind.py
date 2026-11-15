import json, sys
RUN = r"<repo>/channels/nukeit/research/topic_finder/2026-11-14/candidates.json"
F2 = r"<work folder>/tests/fix2"
blind = json.load(open(F2 + "/blind_scores_T.json", encoding="utf-8"))["scores"]
WHY = {
 ("T1","D1"): "A clear question viewers can guess at: why would Rupert Murdoch's son buy a Chennai sweet shop?",
 ("T1","D7"): "Mild interest, with some pride and worry about our Tamil brand",
 ("T1","D8"): "A good fact to retell: Murdoch's son now controls A2B",
 ("T1","D10"): "Named people with a goal: the founders, Murdoch and Uday Shankar",
 ("T1","D12"): "Deal news that needs a timeless reframe; a later listing plan may bring it back",
 ("T2","D1"): "A clear question viewers can guess at; many already suspect popcorn (ticket ₹298, snacks ₹153 a head)",
 ("T2","D4"): "Theatre, distributor, snack suppliers and you, with GST and ads around them",
 ("T2","D6"): "Mildly surprising: many already joke about popcorn prices; per rupee, food keeps more",
 ("T2","D8"): "A good fact to retell: the theatre keeps ₹78 of your ₹100 popcorn, ₹56 of your ticket",
 ("T2","D9"): "No pride angle (Chennai's Sathyam is now part of PVR INOX)",
 ("T2","D10"): "A faceless chain; the single screens that closed are a side story",
 ("T3","D1"): "A clear question viewers can guess at: why is the bank so keen to sell me insurance?",
 ("T3","D4"): "Bank, insurer and you, with staff targets behind it: a 3-player deal",
 ("T3","D7"): "One clear feeling: fair anger the regulator's own paper supports",
 ("T3","D11"): "One clear action: ask before taking bundled cover with the next loan",
 ("T4","D1"): "A clear question: the title gives the answer, so the pull is how and why trusts own Tata Sons",
 ("T4","D2"): "Tata salt, tea and Tanishq reach most homes, but the title is about ownership, not the products",
 ("T4","D6"): "Clear flip: charity trusts, not a billionaire, own most of Tata Sons",
 ("T4","D7"): "One clear feeling: awe at the trusts' scale and the Ratan Tata story",
 ("T4","D8"): "A good fact to retell: charity trusts own 66% of Tata Sons",
 ("T4","D9"): "An Indian angle; the Tamil Nadu government company that built Titan with Tata is a side note",
 ("T4","D10"): "Named people with a goal: Noel Tata, the chairman and the Mistry family",
 ("T5","D4"): "Milk firm, gas company, tea brand, sugar, landlord and shop: many players, no surprising owner",
 ("T5","D6"): "Mildly surprising: the shop earns little; suppliers earn more",
 ("T5","D7"): "Mild sympathy for the tea master",
 ("T5","D10"): "A tea shop owner, not a named character with a turn",
 ("T6","D3"): "Macro money: loan interest and spares are costs they pay knowingly",
 ("T6","D7"): "One clear feeling: awe at one family's reach, plus a family dispute",
 ("T6","D9"): "A clear Tamil angle: a Madurai bus service grew into a global bike maker",
 ("T7","D4"): "Government, telecom firm, tower firms and you: a few players",
 ("T7","D7"): "Mild worry about the next hike",
 ("T7","D11"): "General awareness: pick the plan you use",
 ("T8","D3"): "Gamers' own money, but most viewers will not buy",
 ("T8","D4"): "Sony, Rockstar, government taxes and the shop: a few players",
 ("T8","D6"): "Mildly surprising: the console, not the game, is the real cost",
 ("T8","D11"): "General awareness: a buy-or-wait choice for gamers",
 ("T8","D12"): "A scheduled peak inside our window: the launch is 9 days before we publish",
 ("T9","D1"): "A clear question viewers can guess at: gold fell, so why did my bill not fall?",
 ("T9","D2"): "Most Tamil families buy gold, but not every month",
 ("T9","D4"): "Jeweller, GST and you, with wastage and making charges: a 3-player deal",
 ("T10","D6"): "A clear surprise: the chip king steps down",
 ("T10","D12"): "Shock news that needs a timeless reframe",
}
d = json.load(open(RUN, encoding="utf-8"))
changed = 0
for c in d["candidates"]:
    for k, v in c["drivers"].items():
        nb = blind[c["id"]][k]
        if nb != v["score"]:
            if (c["id"], k) not in WHY:
                sys.exit(f"missing why for {c['id']} {k}")
            v["score"] = nb
            v["why"] = WHY[(c["id"], k)]
            changed += 1
d["fix_notes"] = [d["fix_notes"]] if isinstance(d["fix_notes"], str) else d["fix_notes"]
d["fix_notes"].append("15 Nov 2026, review round 2: drivers D1 to D12 of T1 to T10 re-scored blind from the title and one-line angle only "
                      "(SKILL.md A10), by an agent that had not seen the old scores or model/anchor_calibration.csv; research facts stay "
                      "in each driver's why. Scored with scorer offsets for Claude Opus 5.5 (calibrate_scorer.py on the 45 anchors, 15 Nov 2026).")
json.dump(d, open(RUN, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("changed", changed)
