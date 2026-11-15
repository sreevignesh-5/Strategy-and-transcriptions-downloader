"""Add the v4 probe cases (from the final 1.0.1 review) to selftest.py test_round4."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
anchor = '''    slip, _ = stage("James Murdoch's Firm Now Owns Most of A2B", careful="Agreed on 12 Nov, not closed yet [S1].",'''
assert t.count(anchor) == 1
add = '''    over2 = ["Murdoch Takes Control of A2B", "Murdoch Gains Control of A2B", "Murdoch Grabs A2B", "A2B Sold for \\u20b91,600 Crore",
             "A2B Is Now Murdoch's", "A2B Under Murdoch: What Changes?", "A2B's New Majority Owner: Murdoch",
             "Murdoch Closes \\u20b91,600 Crore A2B Deal", "After Murdoch's Takeover, Will A2B Sweets Change?",
             "Murdoch Has 51% of A2B", "A2B Changes Hands", "A2B's Founders Cash Out", "A2B-ai vithuttaanga",
             "A2B Murdoch-ku poiduchu"]
    miss2 = [x for x in over2 if not stage(x)[0]]
    check("stage (final review of 1.0.1): 14 more catchy overclaims are refused on 'agreed' ('Takes Control', 'Sold for', "
          "'Is Now Murdoch's', 'After Murdoch's Takeover', 'Changes Hands', Tanglish 'vithuttaanga')", not miss2, str(miss2))

    def honest(title, stage_, careful, **kw):
        d = copy.deepcopy(doc)
        cc = copy.deepcopy(c)
        cc["title"], cc["value"]["stage"], cc["value"]["careful"] = title + " | In Tamil", stage_, careful
        for k, v in kw.items():
            if k == "why":
                cc["value"]["why_it_works"] = v
            elif k == "d8":
                cc["drivers"]["D8"]["why"] = v
            elif k == "vg":
                cc["value"]["viewer_gets"] = v
        d["candidates"] = [cc]
        return st.stage_problems(d)

    ok_lines = [honest("The Family That Owns A2B Is Selling to Murdoch", "agreed", agreed),
                honest("Who Owns A2B Today, and Who Will Tomorrow?", "agreed", agreed),
                honest("Disney Agreed to Merge With Reliance. Who Controls Your Cricket?", "agreed", agreed),
                honest("Murdoch's Firm Is Buying A2B", "agreed", agreed, why=["Every Chennai family buys A2B sweets [S1]"]),
                honest("Murdoch's Firm Is Buying A2B", "agreed", agreed, d8="A2B now runs 150 outlets [S1]"),
                honest("Murdoch's Firm Is Buying A2B", "agreed", agreed,
                       vg="Who now controls A2B's recipes, and what changes after the deal closes"),
                honest("How Tata Bought Air India Back", "closed", "The deal closed on 27 Jan 2022 [S1]."),
                honest("Airtel in Talks to Buy Tata Play", "talks", "Only talks; nothing is agreed to yet [S1]."),
                honest("What a Proposed New Rule on Gold Loans Means for You", "proposed", "A draft rule [S1]."),
                honest("From 1 Nov, Every Jeweller Must Show Hallmark", "in force", "In force from 1 Nov [S1].")]
    check("stage (final review of 1.0.1): 10 honest lines pass (today's owner, buyers, a pending close, a closed deal "
          "with a cite, 'nothing is agreed to yet' on talks, 'a proposed new rule', a rule in force)",
          not any(ok_lines), str([x[:1] for x in ok_lines if x]))

    def hint(peg_, **kw):
        d = copy.deepcopy(doc)
        cc = copy.deepcopy(c)
        cc["timing"]["peg"] = peg_
        if "why" in kw:
            cc["value"]["why_it_works"] = kw["why"]
        d["candidates"] = [cc]
        return st.stage_checks(d)

    loud = ["Zomato buys Blinkit for $568 million", "HUL sells Pureit to A.O. Smith", "Airtel in talks to buy Tata Play",
            "Reliance Retail picks up 51% in Ed-a-Mamma", "Swiggy to buy Dineout from Times Internet"]
    quiet_ = [hint("Gold fell by more than \\u20b95,000 in 5 days", why=["Swiggy's customer acquisition cost is about \\u20b9500 [S1]"]),
              hint("Banks push loan customers to sell insurance"), hint("Who buys gold in Diwali"),
              hint("Tata Trusts hold a 66% stake in Tata Sons"), hint("Why ads sell the brand, not the product")]
    silent = [x for x in loud if not hint(x)]
    check("check lines (final review of 1.0.1): a 'not a deal' idea gets a check line on real deal pegs ('Zomato buys "
          "Blinkit', 'picks up 51% in') and none on everyday buying words", not silent and not any(quiet_),
          f"silent {silent}; noisy {[q[:1] for q in quiet_ if q]}")
'''
t = t.replace(anchor, add + anchor)
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", p)
