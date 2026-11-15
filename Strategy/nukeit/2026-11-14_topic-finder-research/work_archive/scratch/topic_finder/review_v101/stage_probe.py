import sys
sys.dont_write_bytecode = True
S = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, S + "/scripts")
import score_topics as st, make_page as mp
def probe(title, careful):
    d = {"candidates": [{"id": "T1", "title": title, "value": {"careful": careful}}]}
    return st.stage_problems(d)
titles = [
 "How AI Takes Over Your Job | In Tamil",
 "Chennai Metro Now Runs Till Midnight. Who Pays?",
 "Why Zepto Now Runs 500 Dark Stores",
 "Who Now Controls Your Gold Loan Rate?",
 "When Jio Took Over the Market: the ₹10 Recharge Story",
 "Murdoch Bought A2B for ₹1,600 Crore",
 "Murdoch Buys A2B",
 "A2B Sold to Murdoch's Firm",
 "Murdoch Acquires A2B",
 "Murdoch Is Taking Over A2B",
 "Murdoch's Firm Has Bought A2B",
 "Bodhi Tree Now Holds Most of A2B",
]
for t in titles:
    print(bool(probe(t, "")), "|", t)
print("--- unlock tests with title 'Murdoch Now Owns A2B'")
cares = [
 "The deal is agreed, not closed; we check it has closed before we publish [S3]",
 "The deal is expected to be completed by March 2027 [S3]",
 "The deal hasn't closed yet [S3]",
 "The deal has not yet been completed [S3]",
 "It will be completed after CCI approval [S3]",
 "We will confirm the deal closed before we publish [S3]",
 "The deal closes once CCI says yes [S3]",
 "The deal closed on 2 Dec 2026 [S3]",
 "Completed per joint statement [S3]",
 "Deal is pending; the shop closed one outlet [S3]",
]
for c in cares:
    print("blocked" if probe("Murdoch Now Owns A2B", c) else "UNLOCKED", "|", c)
print("--- source labels")
for w in ["joint statement, not yet located","to read during research: RBI/SEBI filings","www.dtnext.in/news/tamilnadu/x","chat web search notes, 15 Nov 2026","references/channel_card.md","data/x.tsv", "  "]:
    print(repr(mp.source_where(w)))
