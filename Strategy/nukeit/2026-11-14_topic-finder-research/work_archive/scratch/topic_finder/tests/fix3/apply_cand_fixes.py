"""Round 3 edits to today's candidates.json and the bundled example (idempotent: sets values)."""
import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import SK, R

LIM = {"curiosity_point": 110, "viewer_gets": 110, "careful": 110, "who_profits": 200}


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save(p, d):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def src(d, sid):
    return next(s for s in d["sources"] if s["id"] == sid)


def cand(d, cid):
    return next(c for c in d["candidates"] if c["id"] == cid)


def check_len(c):
    v = c["value"]
    for k, n in LIM.items():
        assert len(v[k]) <= n, (c["id"], k, len(v[k]), v[k])
    for w in v["why_it_works"]:
        assert len(w) <= 90, (c["id"], len(w), w)


# ------------------------------------------------------------------ today's run
CP = R + "/channels/nukeit/research/topic_finder/2026-11-14/candidates.json"
d = load(CP)
# trailing newline style of the original file
raw = open(CP, encoding="utf-8").read()

# T1 A2B: wording matches the sources; the companies' joint statement is the primary for a private deal
t1 = cand(d, "T1")
t1["title"] = "Murdoch's Son's Firm Now Controls A2B. Why Pay ₹1,600 Crore for Sweets? | In Tamil"
t1["angle"] = ("Why a firm led by Rupert Murdoch's son paid about ₹1,600 crore for most of a Chennai sweet shop chain: "
               "the money inside your sweet box, and who owns it now.")
t1["value"]["curiosity_point"] = "Why would Murdoch's son's firm pay ₹1,600 crore to control a Chennai sweet shop?"
t1["value"]["why_it_works"] = [
    "A Tamil video on this deal got about 19x its channel's usual in under 2 days [S9]",
    "Local Tamil brands against big money is a top viewer theme [S2]",
    "Big names, a Tamil founder's story and a ₹1,600 crore number [S5][S6]",
]
t1["value"]["careful"] = "Deal size is from the companies' joint statement (A2B is private, so no filing); the stake % is not public."
t1["demand"]["why"] = "A Tamil news video on the deal got about 19x its channel's usual in under 2 days"
t1["data"]["primary_source_ids"] = ["S5"]
t1["data"]["why"] = ("Deal size from the companies' joint statement (via Reuters); A2B is private, so the deal has no filing; "
                     "revenue and profit from MCA filings during research")
t1["fit"]["five_questions"]["rupee_or_data_shock"]["why"] = "₹1,600 crore for a sweet and snack chain [S5][S6]"
s5 = src(d, "S5")
s5["title"] = ("The companies' joint statement, via Reuters: Bodhi Tree, led by James Murdoch (Rupert Murdoch's younger son) "
               "and Uday Shankar, to invest $180 million for a majority stake in Adyar Ananda Bhavan; the exact stake was "
               "not shared (read 15 Nov 2026)")
s5["publisher"] = "Reuters (MarketScreener copy), quoting the companies' joint statement (primary for a private deal)"

# T3 bank: the IRDAI paper was found and read (web version of Part 1 on iib.gov.in, linked from irdai.gov.in)
t3 = cand(d, "T3")
t3["angle"] = ("Lenders push life cover with loans because they earn a cut: IRDAI says payouts on loan-linked cover reached "
               "about 45%. It plans a cap of 2% to 2.5%.")
t3["value"]["why_it_works"] = [
    "IRDAI says payouts on loan-linked life cover rose to about 45% of the premium [S23]",
    "Bank mis-selling is a Tamil viewer theme [S2]",
    "Few Tamil videos explain it, and none passed 1 lakh views [S14]",
]
t3["value"]["careful"] = "The 45% is at loan companies and includes rewards; the 2% to 2.5% cap is only a plan. We give no advice."
t3["fit"]["five_questions"]["rupee_or_data_shock"]["why"] = "IRDAI: payouts on loan-linked life cover rose to about 45% of the premium [S23]"
t3["fit"]["five_questions"]["provable"]["why"] = "IRDAI's consultation paper (read 15 Nov 2026) and bank annual reports"
t3["drivers"]["D8"]["why"] = "IRDAI's own figure, payouts of about 45% on loan-linked cover, is a fact people forward"
t3["data"]["why"] = ("Payouts and the proposed cap come from IRDAI's consultation paper, Part 1 (read on iib.gov.in, "
                     "15 Nov 2026)")
s23 = src(d, "S23")
s23["title"] = ("IRDAI consultation paper on distribution reforms, Part 1 (23 Sep 2026), web version linked from irdai.gov.in: "
                "payouts on Group Credit Life sold through loan companies have risen to around 45% (section 3, para 45); "
                "proposed cap on life cover sold with a loan 2% single premium, 2.5% multi-year (section 8, table B); "
                "read 15 Nov 2026")
s23["publisher"] = "IRDAI, on the Insurance Information Bureau site (primary)"
s23["url"] = "https://iib.gov.in/dr"
s23["date"] = "2026-09-23"
if not any(s["id"] == "S50" for s in d["sources"]):
    d["sources"].append({"id": "S50", "title": "IRDAI's own page for the consultation paper on distribution reforms "
                         "(Part 1 and Part 2 as PDF files; press release dated 23 Sep 2026)",
                         "publisher": "IRDAI", "date": "2026-09-23",
                         "url": "https://irdai.gov.in/web/guest/document-detail?documentId=9852848"})
# S49 is an existing PVR INOX source; an earlier run of this script added it to T3 by mistake
if "S49" in t3["source_ids"]:
    t3["source_ids"].remove("S49")
if "S50" not in t3["source_ids"]:
    t3["source_ids"].append("S50")

# T4 Tata: the curve's own peak date (Wikipedia data ends the day before the run)
t4 = cand(d, "T4")
t4["timing"]["peak_date"] = "2026-10-29"
# S48: Upstox page date
src(d, "S48")["date"] = "2026-04-17"

# plain words: no "wallet stake"
d["routes_checked"]["R3"]["note"] = d["routes_checked"]["R3"]["note"].replace(
    "a Tamil wallet stake", "a money link to Tamil viewers")
t10 = cand(d, "T10")
t10["angle"] = t10["angle"].replace("no Indian or Tamil wallet stake", "no money link to Indian or Tamil viewers")
t10["fit"]["why"] = t10["fit"]["why"].replace("no Tamil wallet stake", "no money link to Tamil viewers")

note3 = ("15 Nov 2026, review round 3: T1 title and curiosity point match the sources (a firm led by Rupert Murdoch's son "
         "takes a majority stake; not 'a Hollywood family bought A2B'); '19x in under 2 days'; T1's primary is the "
         "companies' joint statement (S5; A2B is private). T3's IRDAI paper was found and read (S23 now the web version of "
         "Part 1 on iib.gov.in): payouts on Group Credit Life about 45% at loan companies, proposed cap 2% to 2.5%; the "
         "28% was dropped from the card (in the paper, 28% is premium growth, not a commission). T4 timing has the curve's "
         "peak_date. S48 date corrected to 17 Apr 2026.")
if not any(n.startswith("15 Nov 2026, review round 3") for n in d["fix_notes"]):
    d["fix_notes"].append(note3)
for c in d["candidates"]:
    check_len(c)
save(CP, d)
print("today's candidates.json updated")

# ------------------------------------------------------------------ the bundled example
EP = SK + "/assets/candidates_example.json"
e = load(EP)
s11 = src(e, "S11")
s11["title"] = ("Hallmarking FAQ for consumers: the bill must show each article, its net weight, purity and the hallmarking "
                "charge; hallmarking charges do not include making or wastage charges (read 15 Nov 2026)")
s11["publisher"] = "Bureau of Indian Standards (primary)"
s11["url"] = "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/common-consumer-faq/?lang=en"
s11["date"] = "2026-11-15"
for c in e["candidates"]:
    check_len(c)
save(EP, e)
print("example updated")
