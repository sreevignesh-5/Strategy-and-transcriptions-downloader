"""Regression cases for the v3 deal-stage check (value.stage required), from the 1.0.1 reviews and confirmation."""
import copy
import json
import sys
from pathlib import Path

SK = Path(sys.argv[1])
sys.path.insert(0, str(SK / "scripts"))
import score_topics as st  # noqa: E402

doc = json.loads((SK / "assets" / "candidates_example.json").read_text(encoding="utf-8"))
base = doc["candidates"][0]
DEAL_PEG = "Bodhi Tree to buy most of A2B for $180 million"
AGREED = "The deal is agreed, not closed; we check it has closed before we publish [S1]."

NORMAL = [
    "Why Jio Took Over Your Data Habit", "How Reels Took Over Tamil Cinema", "How Saravana Stores Took Over T Nagar",
    "Why Chinese Phones Took Over Indian Pockets", "Who Now Runs Chennai's Biggest Bus Routes?",
    "Why Every Shop Now Runs on UPI", "Your Metro Now Runs Till Midnight. Who Pays?", "Tamil Nadu Has Bought Into EVs. Why?",
    "Jio vandhu ellaa data-vum took over pannidichu", "Why Malls Have Taken Over Weekend Shopping",
    "Quick Commerce Takes Over Your Kirana's Customers", "Why Indians Have Bought More Gold Than Ever",
    "How Amul Now Controls 40% of India's Butter", "How AI Takes Over Your Job", "Who Now Controls Your Gold Loan Rate?",
    "Who Really Owns Tata?", "Tata Trusts Own 66% of Tata Sons", "Who Runs Your Ration Shop",
    "Up To 80% Off Is a Trick. Here's How It Fools You",
]
OVERCLAIM = [
    "James Murdoch's Firm Now Owns Most of A2B", "Murdoch Took Over A2B", "Murdoch Takes Over A2B",
    "A2B Is Now Owned by Murdoch's Firm", "Murdoch's Firm Acquires A2B", "Murdoch's Firm Acquired A2B",
    "Murdoch's Firm Bought A2B for ₹1,600 Crore", "Murdoch Has Taken Control of A2B", "Murdoch Now Has Control of A2B",
    "A2B Now Belongs to Murdoch", "Murdoch's Son: The New Owner of A2B", "Murdoch Firm Completes A2B Buy",
    "Murdoch's firm took-over A2B", "Murdoch now  owns A2B", "Murdoch A2B-ah vaangitaaru", "A2B ippo Murdoch kaila",
    "A2B-oda pudhu owner Murdoch", "A2B Sold to Murdoch's Firm", "Bodhi Tree Now Holds Most of A2B",
    "Murdoch Owns Most of A2B", "Murdoch Controls A2B", "Murdoch Took Control of A2B", "Murdoch Purchased A2B",
    "Murdoch Buys A2B", "Murdoch Snaps Up A2B", "A2B Is Now Under Murdoch", "Murdoch Owns A2B Now",
    "Bodhi Tree Holds 51% of A2B",
]
SAFE_AGREED = [
    "Murdoch's Son's Firm Is Taking Control of A2B", "Murdoch's Firm Is Buying A2B",
    "Murdoch's Firm Agreed to Pay ₹1,600 Crore for A2B", "Why Pay ₹1,600 Crore for a Sweet Shop?",
    "Who Will Own A2B?",
]


def run(title, stage="not a deal", careful=None, peg=None, d8=None, drop_stage=False):
    d = copy.deepcopy(doc)
    c = copy.deepcopy(base)
    c["title"] = title + " | In Tamil"
    c["value"]["stage"] = stage
    if drop_stage:
        del c["value"]["stage"]
    if careful is not None:
        c["value"]["careful"] = careful
    if peg is not None:
        c["timing"]["peg"] = peg
    if d8 is not None:
        c["drivers"]["D8"]["why"] = d8
    d["candidates"] = [c]
    return st.stage_problems(d), st.stage_checks(d)


bad = []
for t in NORMAL:
    p, _ = run(t)
    if p:
        bad.append(("false block", t, p[0][:100]))
for t in OVERCLAIM:
    p, _ = run(t, "agreed", AGREED, DEAL_PEG)
    if not p:
        bad.append(("missed, agreed", t))
for t in SAFE_AGREED:
    p, _ = run(t, "agreed", AGREED, DEAL_PEG)
    if p:
        bad.append(("false block, agreed", t, p[0][:100]))
p, _ = run("Murdoch's Firm Is Buying A2B", "talks", "Only talks so far [S1].", DEAL_PEG)
if not p:
    bad.append(("talks: 'is buying' passed",))
p, _ = run("James Murdoch's Firm Now Owns Most of A2B", drop_stage=True, careful="Agreed on 12 Nov, not closed yet [S1].",
           peg=DEAL_PEG, d8="Murdoch now controls A2B")
if not p or "missing" not in p[0]:
    bad.append(("realistic slip: missing stage not refused", p[:1]))
p, ch = run("James Murdoch's Firm Now Owns Most of A2B", "not a deal", "Agreed on 12 Nov, not closed yet [S1].", DEAL_PEG)
if p or not ch:
    bad.append(("not a deal on a real deal: should pass with a check line", p[:1], ch[:1]))
if run("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S1].", DEAL_PEG)[0]:
    bad.append(("closed with a real cite blocked",))
if not run("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S99].", DEAL_PEG)[0]:
    bad.append(("closed with an unknown cite passed",))
if not run("Murdoch's Firm Is Taking Control of A2B", "agreed", AGREED, DEAL_PEG, d8="Rupert Murdoch's son now controls A2B")[0]:
    bad.append(("missed in D8 why",))
if not run("Murdoch's Firm Is Taking Control of A2B", "agreed", "Bodhi Tree now owns 51% [S1].", DEAL_PEG)[0]:
    bad.append(("missed in Careful",))
if not run("New Rule: Every Jeweller Now Must Show Wastage", "proposed", "A draft rule [S1].")[0]:
    bad.append(("proposed: 'now must' passed",))
if run("From 1 Nov, Every Jeweller Must Show Wastage", "in force", "In force from 1 Nov [S1].")[0]:
    bad.append(("in force blocked",))
if not run("X", "done")[0]:
    bad.append(("bad stage value passed",))
for weird in (5, True, 1.5, None, "x", [[1]], {"a": 1}, [1, 2]):
    for fn in (st.stage_problems, st.stage_checks, st.text_problems, st.cite_problems):
        try:
            fn({"candidates": weird})
            fn(weird)
        except Exception as e:  # noqa: BLE001
            bad.append(("crash", fn.__name__, repr(weird), repr(e)))
print(f"normal {len(NORMAL)}, overclaim {len(OVERCLAIM)}, safe {len(SAFE_AGREED)}; problems: {len(bad)}")
for b in bad:
    print(" ", b)
