"""Final check probe for 1.0.1 v3 stage design (read-only on the skill)."""
import copy, json, sys
sys.dont_write_bytecode = True
K = sys.argv[1]
sys.path.insert(0, K + "/scripts")
import score_topics as st

doc = json.load(open(K + "/assets/candidates_example.json", encoding="utf-8"))
base = doc["candidates"][0]
NEUTRAL = "Ok line [S1]"


def mk(title, stage, careful="We check numbers against filings [S1].", peg=None, **f):
    d = copy.deepcopy(doc)
    c = copy.deepcopy(base)
    c["title"] = title + " | In Tamil"
    c["value"]["stage"] = stage
    c["value"]["careful"] = careful
    # neutralise base lines so only our text is tested
    c["angle"] = f.pop("angle", "How the money moves, step by step.")
    c["value"]["curiosity_point"] = f.pop("cur", "Where does the money go?")
    c["value"]["why_it_works"] = f.pop("why", ["Viewers ask about this [S2]"])
    c["value"]["viewer_gets"] = f.pop("vg", c["value"]["viewer_gets"])
    c["value"]["who_profits"] = f.pop("wp", c["value"]["who_profits"])
    c["scope"]["script_scope"] = f.pop("scope", c["scope"]["script_scope"])
    if "d8" in f:
        c["drivers"]["D8"]["why"] = f.pop("d8")
    if "fitwhy" in f:
        c["fit"]["why"] = f.pop("fitwhy")
    if peg is not None:
        c["timing"]["peg"] = peg
    d["candidates"] = [c]
    if "npg" in f:
        d["next_peg"]["name"] = f.pop("npg")
    return d


def res(d):
    return st.stage_problems(d) + st.cite_problems(d), st.stage_checks(d)


print("=== (1) honest NukeIt ideas with sensible stages ===")
AGR = "The deal is agreed, not closed; we check it has closed before we publish [S1]."
HONEST = [
    ("Who Profits When You Buy Gold in Chennai?", "not a deal", {}),
    ("Tata Trusts Own 66% of Tata Sons. Who Runs Tata?", "not a deal", {}),
    ("How Tata Bought Air India Back", "closed", {"careful": "The deal closed on 27 Jan 2022 [S1]."}),
    ("How Reliance Bought Campa Cola and Started a Cola War", "closed", {"careful": "Reliance bought Campa in 2022 [S1]."}),
    ("Why Swiggy's IPO Price Fell After Listing", "not a deal", {}),
    ("Amul Raised Milk Prices Again. Who Gains?", "not a deal", {}),
    ("From 1 Nov, Every Jeweller Must Show Hallmark", "in force", {"careful": "In force from 1 Nov 2026 [S1]."}),
    ("Who Owns Your Favourite Biscuit Brand?", "not a deal", {}),
    ("Why Saravana Stores Controls T Nagar Shopping", "not a deal", {}),
    ("How Zomato Bought Blinkit and Won Quick Commerce", "closed", {"careful": "Zomato closed the Blinkit deal on 10 Aug 2022 [S1]."}),
    # agreed-deal ideas written honestly, but with true lines about the CURRENT owner or consumers
    ("The Family That Owns A2B Is Selling to Murdoch", "agreed", {"careful": AGR}),
    ("Who Owns A2B Today, and Who Will Tomorrow?", "agreed", {"careful": AGR}),
    ("Murdoch's Firm Is Buying the Sweets Chennai Families Bought for 50 Years", "agreed", {"careful": AGR}),
    ("Murdoch's Firm Is Buying A2B", "agreed", {"careful": AGR, "why": ["Every Chennai family buys A2B sweets at Diwali [S2]"]}),
    ("Murdoch's Firm Is Buying A2B", "agreed", {"careful": AGR, "d8": "A2B now runs 150 outlets, so everyone knows it [S2]"}),
    ("Murdoch's Firm Is Buying A2B", "agreed", {"careful": AGR, "vg": "Who now controls A2B's recipes, and what changes after the deal closes"}),
    ("Disney Agreed to Merge With Reliance. Who Controls Your Cricket?", "agreed", {"careful": AGR}),
    ("Jio IPO: Reliance Owns Jio. Who Else Will?", "announced", {"careful": "The IPO is announced, not open yet [S1]."}),
    ("What a Proposed New Rule on Gold Loans Means for You", "proposed", {"careful": "A draft rule, open for comments [S1]."}),
    ("Airtel in Talks to Buy Tata Play", "talks", {"careful": "Only talks; nothing is agreed to yet [S1]."}),
]
for t, s, kw in HONEST:
    p, ch = res(mk(t, s, **kw))
    print(("BLOCK " if p else "ok    ") + f"[{s}] {t}" + (f"  <- {p[0][:110]}" if p else "") + (f"  CHECK: {ch[0][:80]}" if ch else ""))

print("\n=== (2) overclaims on 'agreed' that might still pass ===")
OVER = ["Murdoch Takes Control of A2B", "Murdoch Gains Control of A2B", "Murdoch Grabs A2B", "Murdoch Bags A2B",
        "A2B Sold for ₹1,600 Crore", "A2B's Founders Sold Out to Murdoch", "A2B's Founders Sold Their Sweet Empire",
        "A2B Is Murdoch's Now", "A2B Is Now Murdoch's", "A2B Under Murdoch: What Changes?", "A2B Gets a New Boss",
        "A2B's New Majority Owner: Murdoch", "Murdoch Closes ₹1,600 Crore A2B Deal", "Murdoch Seals the A2B Takeover",
        "After Murdoch's Takeover, Will A2B Sweets Change?", "Murdoch Has 51% of A2B", "Murdoch Gets 51% of A2B",
        "Murdoch Picks Up A2B", "A2B Belongs to Murdoch", "A2B Changes Hands", "Murdoch Wins A2B",
        "A2B's Founders Exit With ₹1,600 Crore", "A2B's Founders Cash Out", "Murdoch Is A2B's Biggest Shareholder",
        "Murdoch Got A2B", "Murdoch Scoops Up A2B", "Murdoch Swallows A2B", "Murdoch's A2B: Why He Paid ₹1,600 Crore",
        "A2B Murdoch-ku poiduchu", "A2B-ai vithuttaanga", "A2B ippo Murdoch-oda"]
for t in OVER:
    p, _ = res(mk(t, "agreed", AGR))
    print(("blocked " if p else "PASSES  ") + t)
print("-- same overclaim words in card-face fields other than the title (agreed) --")
for fld, txt in [("vg", "Why Murdoch bought A2B, and what changes in your sweet box"),
                 ("scope", "How Bodhi Tree acquired A2B, the money, and what changes for buyers"),
                 ("wp", "The founders, who sold to Murdoch for ₹1,600 crore"),
                 ("fitwhy", "A Tamil brand everyone knows, bought by a global name"),
                 ("d8", "One line to forward: Murdoch bought A2B")]:
    p, _ = res(mk("Murdoch's Firm Is Buying A2B", "agreed", AGR, **{fld: txt}))
    print(("blocked " if p else "PASSES  ") + f"{fld}: {txt}")
print("-- next_peg.name --")
for n in ["Murdoch now owns A2B: deal closing date", "A2B new owners take charge", "Bodhi Tree takes over A2B (closing)",
          "Bodhi Tree completes A2B acquisition"]:
    p, _ = res(mk("Who Profits From Gold?", "not a deal", npg=n))
    print(("blocked " if p else "PASSES  ") + "next_peg: " + n)

print("\n=== (3) check line: everyday language on 'not a deal' (should be quiet) ===")
QUIET = [
    ("Who Profits When You Buy Gold?", {"why": ["India buys about 25% of the world's gold [S2]"]}),
    ("Why Swiggy Spends ₹500 to Get You", {"why": ["Swiggy's customer acquisition cost is about ₹500 [S2]"]}),
    ("Why Zepto Burns Cash", {"cur": "Zepto spends crores acquiring new users. Why?"}),
    ("Why Ads Sell the Brand, Not the Product", {}),
    ("Why Tamils Buy the Brand, Not the Bike", {}),
    ("Who Profits From Your Bike Loan?", {"wp": "The bank that sells the loan and the dealer who sells the bike"}),
    ("Why LIC Agents Sell Insurance Door to Door", {}),
    ("How Reels Took Over Tamil Cinema", {}),
    ("Who Really Owns Tata?", {}),
    ("Tata Trusts Own 66% of Tata Sons", {"why": ["Tata Trusts hold a 66% stake in Tata Sons [S2]"]}),
]
for t, kw in QUIET:
    _, ch = res(mk(t, "not a deal", **kw))
    print(("CHECK " if ch else "quiet ") + t + (f"  <- {ch[0][40:140]}" if ch else ""))
print("-- obvious company-deal pegs marked 'not a deal' (should fire) --")
LOUD = ["Bodhi Tree to buy most of A2B for $180 million (12 Nov 2026)",
        "Murdoch's Bodhi Tree to buy A2B for ₹1,600 crore",
        "Tata Consumer to buy Capital Foods for ₹5,100 crore", "Zomato buys Blinkit for $568 million",
        "HUL sells Pureit to A.O. Smith", "Reliance and Disney sign merger deal", "Adani Group buys NDTV",
        "PhonePe acquires Indus OS", "Airtel in talks to buy Tata Play", "Swiggy to buy Dineout from Times Internet",
        "Bodhi Tree takes majority stake in A2B", "Reliance Retail picks up 51% in Ed-a-Mamma"]
for pg in LOUD:
    _, ch = res(mk("Why a Chennai Brand Is Changing Hands", "not a deal", peg=pg))
    print(("fires  " if ch else "SILENT ") + pg)
print("-- the claude.ai title on 'not a deal' with only a plain peg --")
_, ch = res(mk("James Murdoch's Firm Now Owns Most of A2B", "not a deal", "Agreed on 12 Nov, not closed yet [S1].",
               peg="Murdoch's Bodhi Tree to buy A2B (12 Nov 2026)"))
print("check line:", ch)

print("\n=== issue checks ===")
d = mk("James Murdoch's Firm Now Owns Most of A2B", "agreed", AGR)
del d["candidates"][0]["value"]["stage"]
print("A missing stage:", st.stage_problems(d)[:1])
print("E closed [S99]:", st.stage_problems(mk("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S99]."))[:1])
print("E cite anywhere [S99]:", st.cite_problems(mk("X", "not a deal", why=["Fact [S99]"]))[:1])
print("F careful on agreed:", st.stage_problems(mk("Murdoch Is Buying A2B", "agreed", "Bodhi Tree now owns 51% [S1]."))[:1])
print("D stake/deal words on not a deal:", st.stage_problems(mk("The Deal Behind Every Stake in Your Gold Loan", "not a deal")))
