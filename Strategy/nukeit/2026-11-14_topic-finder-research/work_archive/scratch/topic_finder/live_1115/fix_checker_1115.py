"""Apply the 15 Nov 2026 checker fixes to candidates.json (run with python -X utf8 <this> <candidates.json>)."""
import json, sys, shutil

path = sys.argv[1]
import os
shutil.copy(path, os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidates_before_checker_fix.json"))
d = json.load(open(path, encoding="utf-8"))
C = {c["id"]: c for c in d["candidates"]}
S = {s["id"]: s for s in d["sources"]}

def add_source(src):
    assert src["id"] not in S
    d["sources"].append(src)
    S[src["id"]] = src

add_source({"id": "S34", "title": "HUL hikes Wheel, Surf Excel and Rin prices: Surf Excel Quick Wash 1 kg ₹235 to ₹245, Easy Wash 1 kg ₹167 to ₹172 (dealer checks; no date given for the new MRP)",
            "publisher": "NewsKarnataka", "date": "2026-10-07",
            "url": "https://www.newskarnataka.com/business/hul-hikes-wheel-surf-excel-and-rin-prices/07102026/", "read": True})
add_source({"id": "S35", "title": "Petrol and diesel prices up ₹3 a litre each on 15 May 2026, 'the first increase in fuel prices since 2022'",
            "publisher": "Angel One", "date": "2026-05-15",
            "url": "https://www.angelone.in/news/economy/petrol-and-diesel-prices-today-india-increases-fuel-prices-by-3-per-litre-each-may-15-2026", "read": True})
add_source({"id": "S36", "title": "TASMAC retail outlets remain State-run as govt revises rules for private bars; the 23 Oct notification does not hand shop operation to private players",
            "publisher": "DT Next", "date": "2026-11-02",
            "url": "https://www.dtnext.in/news/tamilnadu/tasmac-retail-outlets-remain-state-run-as-govt-revises-rules-for-private-bars", "read": True})
add_source({"id": "S37", "title": "Why banks are not raising FD rates despite RBI's Oct 7 repo rate hike (ample funds, foreign-currency deposit inflows)",
            "publisher": "The Federal", "date": "2026-10-21",
            "url": "https://thefederal.com/category/business/why-banks-are-not-raising-fd-rates-despite-rbis-repo-rate-hike-260193", "read": True})
add_source({"id": "S38", "title": "Reserve Bank of India (Interest Rates on Loans and Advances) Directions, 2026, draft for comments: floating-rate benchmark reset 'not exceeding three months' (para 12(i)); page last updated 14 Nov 2026",
            "publisher": "Reserve Bank of India", "date": "2026-11-14",
            "url": "https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=5143", "read": True})

# S13: correct title (checker low issue), now read
S["S13"]["title"] = "Petrol, diesel prices rise for third time this month (23 May 2026): Delhi diesel ₹92.49, Kolkata petrol ₹110.64, Chennai petrol ₹105.31"
S["S13"]["read"] = True

# A4: Reddit fallback was run
d["listening"]["reddit"] = "2 of 4 feeds, then HTTP 429; Reddit via web search for the top 6 ideas found no new threads"

# T8 (medium): drop the after-Diwali twist, name the pack, add the 7 Oct report
t = C["T8"]
t["title"] = "Surf Excel Now ₹245, Not ₹235. Why Do Brands Raise Prices in Small Steps? | In Tamil"
t["angle"] = "HUL raised Surf Excel Quick Wash 1 kg from ₹235 to ₹245 (reported 7 Oct); other packs rose ₹1 to ₹10. Why brands raise prices in small steps we barely notice."
t["timing"]["peg"] = "HUL raises Surf Excel, Rin and Wheel prices (first dated report 7 Oct 2026; Upstox 11 Nov)"
t["timing"]["peg_date"] = "2026-10-07"
t["timing"]["source_ids"] = ["S5", "S26", "S34"]
t["drivers"]["D1"]["why"] = "Clear question: why raise a price ₹5 or ₹10 at a time?"
t["drivers"]["D4"]["why"] = "One trick: small steps under the price we notice"
t["drivers"]["D6"]["why"] = "Clear flip: small steps are chosen so we barely notice"
t["drivers"]["D8"]["why"] = "Good fact: Surf Excel Quick Wash 1 kg, ₹235 to ₹245 [S34]"
t["drivers"]["D12"]["why"] = "News from October; price rounds keep coming"
t["fit"]["five_questions"]["rupee_or_data_shock"]["why"] = "Surf Excel Quick Wash 1 kg: ₹235 to ₹245 [S34][S26]"
t["fit"]["five_questions"]["new_angle"]["why"] = "A small-steps pricing Short, not our shrinkflation video"
t["value"]["curiosity_point"] = "Why do brands raise prices ₹5 or ₹10 at a time, not all at once?"
t["value"]["viewer_gets"] = "They spot small price steps on daily brands and check the MRP before they buy"
t["value"]["why_it_works"] = ["Surf Excel Quick Wash 1 kg went from ₹235 to ₹245 [S34]", "Price tricks are a top viewer theme [S2]"]
t["value"]["who_profits"] = "The brand protects its margin a few rupees at a time, so most buyers do not switch"
t["value"]["careful"] = "No report dates the new MRP, so we never say it came after Diwali; HUL cites input costs [S26]."
t["scope"]["script_scope"] = "One pack, two prices, one small-steps trick; 60 seconds."
t["source_ids"] = ["S2", "S3", "S5", "S26", "S27", "S34"]

# T7 (medium): repeat of our own Shorts with no clearly new angle -> drop at Step 1
t = C["T7"]
t["fit"]["repeat_of"] = "No More Fake Discounts? New Rules for Online Shopping (Short, 3 Nov 2026); also our two Price Anchor Shorts (Jan 2025)"
t["fit"]["new_angle_on_repeat"] = None
t["fit"]["five_questions"]["new_angle"] = {"yes": False, "why": "Our 3 Nov Short did struck-out prices and our Price Anchor Shorts did anchoring"}

# T3 (medium + low): record the repeat and the new angle; fix the May claim and S13
t = C["T3"]
t["angle"] = "A war far away pushed crude up, and pump prices rose in May 2026, the first rise since 2022. Follow ₹100 at a Chennai pump: oil, Delhi's tax, the state's tax, the dealer."
t["fit"]["repeat_of"] = "The Hidden Truth Behind Petrol Prices #tamil (Short, 1 Jul 2026, 31,454 views)"
t["fit"]["new_angle_on_repeat"] = "a long sequel to our July Short on the ₹100 split: it adds the war, the oil companies' losses before the May 2026 rises, and who absorbed them"
t["fit"]["five_questions"]["new_angle"]["why"] = "Long sequel to our July petrol Short; older Tamil videos ask centre against state, ours starts from the war"
t["fit"]["five_questions"]["rupee_or_data_shock"]["why"] = "Pump prices up ₹3 a litre on 15 May 2026 [S35]; Chennai petrol ₹105.31 on 23 May [S13]"
t["value"]["why_it_works"] = [
    "A Tamil video on a petrol bunk's earnings did 4.86x its channel's usual [S14]",
    "Our July petrol split Short got 31,454 views [S30]",
    "Pump prices rose in May 2026, the first rise since 2022 [S35]",
]
t["source_ids"] = ["S2", "S4", "S12", "S13", "S14", "S30", "S35"]

# T6 (medium + low): honest demand, sourced FD premise, plain words
t = C["T6"]
t["title"] = "Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow | In Tamil"
t["angle"] = "RBI raised its key rate to 5.50% on 7 Oct. Loans tied to it must reset within 3 months, so our EMI or loan tenure grows; FDs have no such rule and banks are slow to move them."
t["drivers"]["D8"]["why"] = "A good fact: loans tied to RBI's rate reset at least every 3 months [S23][S38]"
t["drivers"]["D6"]["why"] = "Clear flip: a rule makes your loan reset; nothing makes your FD move [S23][S37]"
t["demand"]["level"] = 1
t["demand"]["evidence"] = [e for e in t["demand"]["evidence"] if e["kind"] != "fresh_comments"]
t["demand"]["why"] = "One ask kind (theme 8); this run's EMI comment matches were jokes about an ad, not asks"
t["value"]["curiosity_point"] = "RBI raised its key rate to 5.50%. Why does your loan feel it before your FD?"
t["value"]["why_it_works"] = [
    "RBI raised its key rate to 5.50% on 7 Oct [S22]",
    "Loans tied to RBI's rate change at least every 3 months [S23][S38]",
    "Banks have not raised FD rates since; they have enough money [S37]",
]
t["value"]["viewer_gets"] = "They can check when their loan resets, whether the EMI or the tenure grew, and ask why their FD has not moved"
t["value"]["who_profits"] = "When rates rise, the bank collects more on repo-linked (EBLR) loans within 3 months, while deposit rates follow at the bank's own pace; the gap widens the bank's margin for a while"
t["value"]["careful"] = "Only repo-linked (EBLR) loans; MCLR loans reset in 6 to 12 months. Reset rule rechecked [S38]."
t["data"]["why"] = "RBI's MPC minutes (21 Oct 2026), its 2019 circular and the 2026 draft Directions, read on rbi.org.in"
t["data"]["primary_source_ids"] = ["S22", "S23", "S38"]
t["source_ids"] = ["S2", "S4", "S22", "S23", "S24", "S25", "S37", "S38"]

# T4 (low): sourced tax share; shop plan at its real stage
t = C["T4"]
t["drivers"]["D6"]["why"] = "Clear flip: liquor gives nearly 26% of the state's own tax revenue (2025-26) [S16]"
t["value"]["careful"] = "No drinking promotion. Private-run city shops are only a plan; a 23 Oct order kept shops State-run [S36]."
if "S36" not in t["source_ids"]:
    t["source_ids"].append("S36")

# T1 (low): no unsourced monsoon number
t = C["T1"]
t["drivers"]["D7"]["why"] = "Fair anger in a weak monsoon year so far (r/Chennai worry [S7])"
for e in t["demand"]["evidence"]:
    if "12.6%" in e["text"]:
        e["text"] = "r/Chennai, 12 Nov: a post says the monsoon is short and people fear another Day Zero"

d.setdefault("fix_notes", []).append(
    "15 Nov 2026 checker fixes: T8 after-Diwali twist dropped (7 Oct report S34); T7 dropped as a repeat of our 3 Nov and Price Anchor Shorts; "
    "T3 repeat of our July petrol Short recorded; T6 demand set to 1 (EMI comment matches were noise), FD and reset sources added; "
    "Reddit web-search fallback run for the top 6 ideas (no threads found); T4 and T1 wording sourced.")

for c in d["candidates"]:
    for k in ("title",):
        assert len(c[k]) <= 110, (c["id"], len(c[k]))
    assert len(c["angle"]) <= 200, (c["id"], len(c["angle"]))
    for k in ("viewer_gets", "curiosity_point", "careful"):
        assert len(c["value"][k]) <= 110, (c["id"], k, len(c["value"][k]))
    for w in c["value"]["why_it_works"]:
        assert len(w) <= 90, (c["id"], w, len(w))
for k, v in d["listening"].items():
    assert len(v) <= 110, (k, len(v))

json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
