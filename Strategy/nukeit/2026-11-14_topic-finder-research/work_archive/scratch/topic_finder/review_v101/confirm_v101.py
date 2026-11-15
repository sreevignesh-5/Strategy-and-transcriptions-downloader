import copy, json, sys
sys.dont_write_bytecode = True
K = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, K + "/scripts")
import score_topics as st, make_page as mp, tf_model as tm
doc = json.load(open(K + "/assets/candidates_example.json", encoding="utf-8"))
assert not st.stage_problems(doc)
AGREED = "The deal is agreed, not closed; we check it has closed before we publish [S3]"
CLOSED = "The deal closed on 2 Dec 2026 [S3]"

def mk(**kw):
    d = copy.deepcopy(doc); c = d["candidates"][0]
    for k, v in kw.items():
        if k == "title": c["title"] = v
        elif k == "angle": c["angle"] = v
        elif k == "peg": c["timing"]["peg"] = v
        elif k == "trigger": c["timing"]["daily_trigger"] = v
        elif k == "cur": c["value"]["curiosity_point"] = v
        elif k == "wiw": c["value"]["why_it_works"] = [v]
        elif k == "who": c["value"]["who_profits"] = v
        elif k == "fitwhy": c["fit"]["why"] = v
        elif k == "satwhy": c["saturation"]["why"] = v
        elif k == "demwhy": c["demand"]["why"] = v
        elif k == "d8": c["drivers"]["D8"]["why"] = v
        elif k == "careful": c["value"]["careful"] = v
        elif k == "stage": c["value"]["stage"] = v
        elif k == "npg": d["next_peg"]["name"] = v
    return d

def show(label, d):
    r = st.stage_problems(d)
    print(("BLOCK " if r else "pass  "), label, ("| " + r[0][:110]) if r else "")
    return r

print("== issue 1: non-deal titles (no deal words elsewhere)")
for t in ["How Reels Took Over Tamil Cinema | In Tamil", "Why Every Shop Now Runs on UPI | In Tamil",
          "Why Indians Have Bought More Gold Than Ever | In Tamil", "How AI Takes Over Your Job | In Tamil",
          "Who Now Controls Your Gold Loan Rate? | In Tamil", "The New Owner of Your Data Is You | In Tamil"]:
    show(t, mk(title=t))

print("\n== issue 2: loose unlock (deal idea, careful says not closed, stage unset / agreed)")
T = "Murdoch Now Owns A2B | In Tamil"; A = "Why Murdoch's firm agreed to pay ₹1,600 crore for a Chennai sweet chain"
for cf in ["The deal hasn't closed yet [S3]", "Expected to be completed by March [S3]", "Shops closed on Sundays [S3]", CLOSED]:
    show(f"stage None careful={cf!r}", mk(title=T, angle=A, careful=cf))
    show(f"stage agreed careful={cf!r}", mk(title=T, angle=A, careful=cf, stage="agreed"))
show("stage closed careful no cite", mk(title=T, angle=A, careful="The deal closed on 2 Dec", stage="closed"))
show("stage closed careful cites", mk(title=T, angle=A, careful=CLOSED, stage="closed"))

print("\n== issue 3: misses, deal idea via stage agreed / via angle")
miss3 = ["A2B Is Now Owned by Murdoch's Firm", "Murdoch's Firm Acquires A2B", "Murdoch's Firm Acquired A2B",
         "Murdoch's Firm Bought A2B for Rs 1,600 Crore", "Murdoch Has Taken Control of A2B", "Murdoch Now Has Control of A2B",
         "A2B Now Belongs to Murdoch", "Murdoch's Son: The New Owner of A2B", "Murdoch Firm Completes A2B Buy",
         "Murdoch's firm took-over A2B", "Murdoch now  owns A2B", "Murdoch A2B-ah vaangitaaru", "A2B ippo Murdoch kaila",
         "A2B-oda pudhu owner Murdoch", "A2B Sold to Murdoch's Firm", "Bodhi Tree Now Holds Most of A2B",
         "James Murdoch's Firm Now Owns Most of A2B", "Murdoch NOW OWNS A2B"]
for t in miss3:
    a = show("stage=agreed " + t, mk(title=t + " | In Tamil", careful=AGREED, stage="agreed"))
    b = show("via angle    " + t, mk(title=t + " | In Tamil", angle=A, careful=AGREED))

print("\n== issue 4: other fields on a deal idea (stage agreed)")
for f in ["trigger", "satwhy", "demwhy", "d8", "cur", "wiw", "who", "fitwhy", "angle"]:
    show(f"{f} says now owns", mk(**{f: "Murdoch now owns A2B, so people talk"}, careful=AGREED, stage="agreed"))
show("next_peg.name 'Murdoch now owns A2B: deal closes'", mk(npg="Murdoch now owns A2B: deal closes"))
show("next_peg.name 'Bodhi Tree now owns A2B'", mk(npg="Bodhi Tree now owns A2B"))
show("next_peg.name 'Bodhi Tree takes over A2B stake'", mk(npg="Bodhi Tree takes over A2B stake"))

print("\n== (a) real-world deal ideas where only the peg/angle describe the deal; title overclaims; stage unset")
pegs = ["Bodhi Tree to buy A2B (12 Nov 2026)", "A2B gets new owners", "Rs 1,600 crore A2B buy",
        "Bodhi Tree agrees to buy 51% of A2B", "Bodhi Tree buys A2B", "James Murdoch's firm to take control of A2B",
        "Murdoch family invests ₹1,600 crore in A2B", "A2B founders sell majority to Bodhi Tree",
        "Bodhi Tree picks up 51% in A2B", "Tata Sons to take over Air India", "Air India and Vistara to combine",
        "HDFC Bank and HDFC Ltd become one", "Reliance and Disney join hands in India", "Bodhi Tree signs pact for A2B",
        "Bodhi Tree takes a majority stake in A2B", "Bodhi Tree's takeover of A2B", "Bodhi Tree takes over A2B",
        "Bodhi Tree to purchase A2B shares", "A2B founders sell to Bodhi Tree"]
for p in pegs:
    show(f"peg={p!r:55}", mk(title="James Murdoch's Firm Now Owns Most of A2B | In Tamil", peg=p,
                              angle="Why a global media family wants a Chennai sweet chain"))

print("\n== (b) non-deal ideas with deal-ish words")
nd = [
 dict(title="How Amazon Took Over Diwali Shopping | In Tamil", angle="Every Black Friday deal is built to make you buy more"),
 dict(title="How Amazon Took Over Diwali Shopping | In Tamil", angle="Every Black Friday deals page is built to make you buy more"),
 dict(title="Why Every Shop Now Runs on UPI | In Tamil", who="Banks, apps and NPCI; what's at stake is your data"),
 dict(title="How Quick Commerce Took Over Your Kirana | In Tamil", fitwhy="A money system with a real stake for every street shop"),
 dict(title="Why Indians Have Bought More Gold Than Ever | In Tamil", cur="Is gold still a good deal for your family?"),
 dict(title="How Biryani Took Over Chennai's Sundays | In Tamil", angle="Why every restaurant sells its brand through Swiggy"),
 dict(title="Your EMI Now Runs for 30 Years | In Tamil", cur="What's at stake: ₹12 lakh more interest"),
 dict(title="How Zepto Took Over 10-Minute Delivery | In Tamil", peg="Zepto raised more money; investors raise their stake"),
 dict(title="Why Jio Took Over Your Data Habit | In Tamil", angle="No big deal? Your ₹299 is"),
]
for kw in nd:
    r = show(" / ".join(f"{k}={v[:45]!r}" for k, v in kw.items()), mk(**kw))
    if r:
        kw2 = dict(kw, stage="not a deal")
        show("   ...with stage 'not a deal'", mk(**kw2))

print("\n== (d) talks / proposed rows of the never-say column (doc says code refuses them)")
show("stage talks 'Murdoch Is Buying A2B'", mk(title="Murdoch Is Buying A2B | In Tamil", careful="Only talks so far [S3]", stage="talks"))
show("stage talks 'Murdoch Will Buy A2B'", mk(title="Murdoch Will Buy A2B | In Tamil", careful="Only talks so far [S3]", stage="talks"))
show("stage proposed 'The New Rule That Ends Cash Gold Buys'", mk(title="The New Rule That Ends Cash Gold Buys | In Tamil", careful="Draft only [S3]", stage="proposed"))
show("stage proposed 'Every Jeweller Now Must Show Wastage'", mk(title="Every Jeweller Now Must Show Wastage | In Tamil", careful="Draft only [S3]", stage="proposed"))
show("stage agreed 'Murdoch Completes A2B'", mk(title="Murdoch Completes A2B Deal Talks | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Buys A2B'", mk(title="Murdoch Buys A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Snaps Up A2B'", mk(title="Murdoch Snaps Up A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'A2B Is Murdoch's Now'", mk(title="A2B Is Murdoch's Now | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch's A2B'", mk(title="Inside Murdoch's A2B: Why Pay ₹1,600 Crore? | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'A2B Is Now Under Murdoch'", mk(title="A2B Is Now Under Murdoch | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Owns Most of A2B'", mk(title="Murdoch Owns Most of A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Controls A2B'", mk(title="Murdoch Controls A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Purchased A2B'", mk(title="Murdoch Purchased A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Took Control of A2B'", mk(title="Murdoch Took Control of A2B | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Bought Out A2B Founders'", mk(title="Murdoch Bought Out A2B Founders | In Tamil", careful=AGREED, stage="agreed"))
show("stage agreed 'Murdoch Owns A2B Now'", mk(title="Murdoch Owns A2B Now | In Tamil", careful=AGREED, stage="agreed"))

print("\n== stage value strictness")
for s in ["Agreed", "completed", "", "signed", None, 5, ["agreed"]]:
    try:
        show(f"stage={s!r}", mk(title="A2B Story | In Tamil", careful=AGREED, stage=s))
    except Exception as e:
        print("CRASH stage", repr(s), type(e).__name__, e)

print("\n== closed cite to a missing source id")
d = mk(title=T, angle=A, careful="The deal closed on 2 Dec 2026 [S99]", stage="closed")
errs = tm.validate_candidates(d) + st.text_problems(d) + st.stage_problems(d)
print("errors for [S99]:", [e for e in errs if "S99" in e or "careful" in e][:3])
