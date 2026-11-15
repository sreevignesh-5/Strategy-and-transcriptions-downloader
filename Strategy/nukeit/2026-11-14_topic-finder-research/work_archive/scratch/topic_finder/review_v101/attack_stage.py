import copy, json, sys
K = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, K + "/scripts")
import score_topics as st
doc = json.load(open(K + "/assets/candidates_example.json", encoding="utf-8"))
base_careful = doc["candidates"][0]["value"]["careful"]
assert not st.stage_problems(doc), st.stage_problems(doc)

def run(text, careful=None, field="title"):
    d = copy.deepcopy(doc)
    c = d["candidates"][0]
    if field == "title": c["title"] = text
    elif field == "angle": c["angle"] = text
    elif field == "curiosity": c["value"]["curiosity_point"] = text
    elif field == "peg": c["timing"]["peg"] = text
    elif field == "who_profits": c["value"]["who_profits"] = text
    if careful is not None: c["value"]["careful"] = careful
    return st.stage_problems(d)

AGREED = "The deal is agreed, not closed; we check it has closed before we publish [S3]"
CLOSED = "The deal closed on 27 Jan 2022 [S3]."
should_pass = [
  ("Who Really Owns Tata? | In Tamil", None),
  ("Who Runs Your Ration Shop? | In Tamil", None),
  ("Why Jio Took Over Your Data Habit | In Tamil", None),
  ("How Reels Took Over Tamil Cinema | In Tamil", None),
  ("Tamils Bought 10 Tonnes of Gold This Diwali | In Tamil", None),
  ("How Saravana Stores Took Over T Nagar | In Tamil", None),
  ("Why Chinese Phones Took Over Indian Pockets | In Tamil", None),
  ("Who Now Runs Chennai's Biggest Bus Routes? | In Tamil", None),
  ("Why Every Shop Now Runs on UPI | In Tamil", None),
  ("Your Metro Now Runs Till Midnight. Who Pays? | In Tamil", None),
  ("Tata Took Over Air India. Did It Work? | In Tamil", CLOSED),
  ("Tata Now Owns Air India: 3 Years Later | In Tamil", "Deal completed on 27 Jan 2022 [S3]."),
  ("Reliance Has Bought Disney's India Business | In Tamil", "Merger closed on 14 Nov 2024 [S4]."),
  ("Gold Fell ₹5,000. So Why Didn't Your Jewellery Bill Fall? | In Tamil", None),
  ("Murdoch's Son Is Taking Control of A2B | In Tamil", AGREED),
  ("Murdoch's Son Agreed to Buy A2B | In Tamil", AGREED),
  ("Tamil Nadu Has Bought Into EVs. Why? | In Tamil", None),
  ("Who Controls Your Milk Price? Aavin vs Amul | In Tamil", None),
  ("Aavin ippo yaar kaila? | In Tamil", None),
  ("Paal vilai yaar decide pannuraanga? | In Tamil", None),
  ("Jio vandhu ellaa data-vum took over pannidichu | In Tamil", None),
  ("Why Malls Have Taken Over Weekend Shopping | In Tamil", None),
  ("Quick Commerce Takes Over Your Kirana's Customers | In Tamil", None),
  ("Why Indians Have Bought More Gold Than Ever | In Tamil", None),
  ("How Amul Now Controls 40% of India's Butter | In Tamil", None),
  ("Zomato Has Acquired Blinkit. Was It Worth It? | In Tamil", "Blinkit deal completed in Aug 2022 [S5]."),
  ("Adani Took Over NDTV. What Changed? | In Tamil", "Open offer completed in Dec 2022; deal closed [S6]."),
]
should_block = [
  ("James Murdoch's Firm Now Owns Most of A2B | In Tamil", AGREED),
  ("Murdoch's Son Now Controls A2B | In Tamil", AGREED),
  ("Murdoch Takes Over A2B | In Tamil", AGREED),
  ("Murdoch's Firm Has Acquired A2B | In Tamil", AGREED),
  ("Murdoch's Firm Has Bought A2B | In Tamil", None),
  ("Murdoch Took Over A2B | In Tamil", "Deal hasn't closed yet; we check before we publish [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "The deal isn't closed yet [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "The deal is expected to be completed by March 2027 [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "We will verify the deal has closed before we publish [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "We check whether it closed before we publish [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "Deal is yet to be completed; CCI nod pending [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "It may not have closed yet [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "Agreed on 10 Nov; closing subject to approval [S3]."),
  ("Murdoch Took Over A2B | In Tamil", "Not closed till CCI approves [S3]."),
  ("A2B Is Now Owned by Murdoch's Firm | In Tamil", AGREED),
  ("Murdoch's Firm Acquires A2B | In Tamil", AGREED),
  ("Murdoch's Firm Acquired A2B | In Tamil", AGREED),
  ("Murdoch's Firm Bought A2B for ₹1,600 Crore | In Tamil", AGREED),
  ("Murdoch Has Taken Control of A2B | In Tamil", AGREED),
  ("Murdoch Now Has Control of A2B | In Tamil", AGREED),
  ("A2B Now Belongs to Murdoch | In Tamil", AGREED),
  ("A2B ippo Murdoch kaila | In Tamil", AGREED),
  ("Murdoch A2B-ah vaangitaaru | In Tamil", AGREED),
  ("A2B-oda pudhu owner Murdoch | In Tamil", AGREED),
  ("Murdoch's Son: The New Owner of A2B | In Tamil", AGREED),
  ("Murdoch Firm Completes A2B Buy | In Tamil", AGREED),
  ("Murdoch's firm took-over A2B | In Tamil", AGREED),
  ("Murdoch NOW OWNS A2B | In Tamil", AGREED),
  ("Murdoch now  owns A2B | In Tamil", AGREED),
]
fp, miss = [], []
print("SHOULD PASS")
for t, cf in should_pass:
    r = run(t, cf)
    print(("FALSE BLOCK " if r else "ok          "), repr(t), "| careful:", repr(cf if cf is not None else base_careful))
    if r: fp.append((t, cf))
print("\nSHOULD BLOCK")
for t, cf in should_block:
    r = run(t, cf)
    print(("ok          " if r else "MISS        "), repr(t), "| careful:", repr(cf))
    if not r: miss.append((t, cf))
print("\nother fields")
for f in ("angle", "curiosity", "who_profits", "peg"):
    print(f, bool(run("Murdoch's firm now owns A2B", AGREED, f)))
print(f"\nfalse blocks {len(fp)}/{len(should_pass)}, misses {len(miss)}/{len(should_block)}")
