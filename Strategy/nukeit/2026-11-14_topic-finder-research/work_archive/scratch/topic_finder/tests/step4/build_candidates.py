# Builds today's real candidates.json (Job A, 14 Nov 2026) from the run files and the research notes.
# Step 4 test run. Writes R/channels/nukeit/research/topic_finder/2026-11-14/candidates.json
import json
from pathlib import Path

R = Path("<repo>")
RUN = R / "channels/nukeit/research/topic_finder/2026-11-14"
sig = json.load(open(RUN / "signals.json", encoding="utf-8"))
sup = {c["id"]: c for c in json.load(open(RUN / "supply.json", encoding="utf-8"))["checks"]}


def gnews(fragment):
    for feed in sig["news"].values():
        for it in feed["items"]:
            if fragment in (it.get("title") or ""):
                return it["url"]
    raise SystemExit("news item not found: " + fragment)


def nums(tid):
    n = sup[tid]["numbers"]
    keep = ("n_tamil", "median_views_tamil", "max_views_tamil", "n_tamil_100k")
    return {k: {x: n[k][x] for x in keep} for k in ("relevance", "this_year")}


def sup_title(tid):
    s = sup[tid]
    r, y = s["numbers"]["relevance"], s["numbers"]["this_year"]
    return (f"YouTube search '{s['query']}': {r['n_tamil']} Tamil long videos (median {r['median_views_tamil']:,} views); "
            f"this year {y['n_tamil']} (median {y['median_views_tamil']:,}; {y['n_tamil_100k']} over 1 lakh)")


def ytq(q):
    return "https://www.youtube.com/results?search_query=" + q.replace(" ", "+")


sources = [
    {"id": "S1", "title": "Google Trends daily trending searches, India and Tamil Nadu (no idea on our 4 pillars in the top 10)", "publisher": "Google Trends RSS", "date": "2026-11-14", "url": "https://trends.google.com/trending/rss?geo=IN-TN"},
    {"id": "S2", "title": "Listening study: 4,008 viewer comments on 39 Tamil YouTube videos, about 1,000 Reddit posts and 372 news items; the 25 themes Tamil viewers want explained", "publisher": "NukeIt topic finder research (report 04)", "date": "2026-11-14", "file": "Strategy/nukeit/2026-11-14_topic-finder-research/research/04_listening.md"},
    {"id": "S3", "title": "Fresh YouTube comments read this run: 987 comments on 12 recent videos of NukeIt and 6 Tamil money and business channels", "publisher": "collect_comments.py (comments.json)", "date": "2026-11-14", "file": "channels/nukeit/research/topic_finder/2026-11-14/comments.json"},
    {"id": "S4", "title": "DinaMani: A2B shares bought for ₹1,600 crore by James Murdoch", "publisher": "DinaMani via Google News", "date": "2026-11-13", "url": gnews("ஏ2பி உணவகத்தின்")},
    {"id": "S5", "title": "Reuters: Murdoch, Shankar firm to take majority stake in south Indian food chain for $180 million (joint statement)", "publisher": "Reuters (MarketScreener copy)", "date": "2026-11-12", "url": "https://www.marketscreener.com/news/murdoch-shankar-firm-to-take-majority-stake-in-south-indian-food-chain-for-180-million-ce785ed8dc8bf423"},
    {"id": "S6", "title": "A2B cedes majority stake to Bodhi Tree in $180 million deal; valuation about $350 million; about 160 outlets in India and 32 abroad", "publisher": "Storyboard18", "date": "2026-11-13", "url": "https://www.storyboard18.com/brand-marketing/bodhi-tree-systems-acquires-majority-stake-in-adyar-ananda-bhavan-ws-l-114689.htm"},
    {"id": "S7", "title": "Adyar Ananda Bhavan sells majority stake to Bodhi Tree for $180 million", "publisher": "Business Standard", "date": "2026-11-12", "url": "https://www.business-standard.com/companies/news/adyar-ananda-bhavan-sells-majority-stake-to-bodhi-tree-for-180-million-126111201795_1.html"},
    {"id": "S8", "title": "Adyar Ananda Bhavan sells majority stake to Bodhi Tree Systems for $180M; Uday Shankar to chair the board", "publisher": "YourStory", "date": "2026-11-12", "url": "https://yourstory.com/2026/11/bodhi-tree-systems-acquires-majority-stake-in-adyar-ananda-bhavan"},
    {"id": "S9", "title": "KING 24x7, A2B deal video (uploaded 13 Nov 2026): 1,59,598 views, about 19x the median (8,250) of the channel's 20 nearest uploads (counted 15 Nov 2026, 00:20 IST)", "publisher": "YouTube", "date": "2026-11-15", "url": "https://www.youtube.com/watch?v=yXayADtkFMs"},
    {"id": "S10", "title": "Wikipedia daily views, 45 days to 13 Nov 2026: Adyar Ananda Bhavan (peak 2,266 on 13 Nov), Tata Sons (peak 1,275 on 29 Oct), Grand Theft Auto VI (74,974 on 13 Nov)", "publisher": "Wikimedia pageviews API (collect_signals.py)", "date": "2026-11-15", "url": "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Adyar_Ananda_Bhavan/daily/20260930/20261114"},
    {"id": "S11", "title": sup_title("T1"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T1"]["query"])},
    {"id": "S12", "title": "Company filings of Adyar Ananda Bhavan Sweets India Pvt Ltd (primary source for revenue and profit), to read during research", "publisher": "Ministry of Corporate Affairs (MCA)", "date": "2026-11-14", "url": "https://www.mca.gov.in"},
    {"id": "S13", "title": sup_title("T2"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T5"]["query"])},
    {"id": "S14", "title": sup_title("T4"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T4"]["query"])},
    {"id": "S15", "title": sup_title("T6"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T6"]["query"])},
    {"id": "S16", "title": sup_title("T3"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T3"]["query"])},
    {"id": "S17", "title": "PVR INOX investor presentation Q1 FY27 (filed 23 Jul 2026): average ticket ₹273, food spend per head ₹161, film hire 43.9% of ticket sales, food raw cost 21.2% of food sales", "publisher": "PVR INOX on BSE (primary)", "date": "2026-07-23", "url": "https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=0c38ab27-2bbe-426d-8cc4-a821561c5856.pdf"},
    {"id": "S18", "title": "PVR INOX Q2 FY27: average ticket ₹298, food spend per head ₹153, film hire 44.5%, food and drink sales ₹668 crore", "publisher": "IndianTelevision.com", "date": "2026-10-28", "url": "https://indiantelevision.com/mam/pvr-inox-posts-its-biggest-quarter-ever-as-net-profit-more-than-doubles/"},
    {"id": "S19", "title": "PVR INOX Q2 FY27 slides: average ticket ₹298, food spend per head ₹153, film hire 44.5%, food raw cost 21.5%", "publisher": "Investing.com", "date": "2026-10-28", "url": "https://ca.investing.com/news/stock-market-news/pvr-inox-q2-fy27-slides-profit-doubles-turns-net-cash-positive-93CH-4909054"},
    {"id": "S20", "title": "Business Ragasiyam, 'how much does a theatre owner earn a month' (uploaded 26 Oct 2026): 10,55,130 views, about 43x the median (24,500) of the channel's other 10 uploads (counted 15 Nov 2026)", "publisher": "YouTube", "date": "2026-11-15", "url": "https://www.youtube.com/watch?v=P5wla0iZk4I"},
    {"id": "S21", "title": "PVR INOX Q2 FY27 earnings call transcript, 28 Oct 2026 (primary; the fetch timed out on 15 Nov, read it during research)", "publisher": "PVR INOX on NSE (primary)", "date": "2026-11-03", "url": "https://nsearchives.nseindia.com/corporate/PVRINOXLTD_03112026181747_PVRINOXEarningsCallTranscript28102026.pdf"},
    {"id": "S22", "title": "IRDAI commission reset: distributor payouts on loan-linked credit life cover capped at 2% to 2.5%, down from up to 45%; comments due 25 Oct 2026; a proposal", "publisher": "Outlook Money", "date": "2026-10-02", "url": "https://www.outlookmoney.com/invest/small-fees-massive-margins-how-irdais-commission-reset-could-halve-bank-insurance-income-for-these-lenders"},
    {"id": "S23", "title": "IRDAI consultation paper 'Recalibrating Economics of Insurance Distribution', 23 Sep 2026 (primary), to read during research", "publisher": "IRDAI", "date": "2026-09-23", "url": "https://irdai.gov.in"},
    {"id": "S24", "title": "Sunil Mittal bats for mobile tariff hikes; says ₹10 to ₹12 a day is affordable", "publisher": "ETV Bharat", "date": "2026-11-12", "url": "https://www.etvbharat.com/en/business/bharti-airtel-founder-sunil-mittal-bats-for-mobile-tariff-hikes-says-rs-10-12-a-day-affordable-enn26111207944"},
    {"id": "S25", "title": "Airtel chief says mobile tariffs need to be ₹350 a month per user; Airtel's revenue per user was ₹271 in the Sep quarter", "publisher": "TelecomTalk", "date": "2026-11-12", "url": "https://telecomtalk.info/airtel-chief-says-mobile-tariffs-need-to-be-rs-350-a-month-per-user/1013908/"},
    {"id": "S26", "title": "Bharti Airtel quarterly results (primary for revenue per user), to read during research", "publisher": "Bharti Airtel", "date": "2026-11-14", "url": "https://www.airtel.in/about-bharti/equity/results"},
    {"id": "S27", "title": "TVS succession: a question of who gets what", "publisher": "Business Today", "date": "2026-11-03", "url": "https://www.businesstoday.in/latest/corporate/story/tvs-succession-a-question-of-who-gets-what-565459-2026-11-03"},
    {"id": "S28", "title": "Tamil competitor outliers, last 12 months: 'TVS Motor Success Story' (The Leader mindset), 3.91 lakh views, 71x its channel's 12-month median, about 31 days old on 11 Nov 2026", "publisher": "NukeIt growth strategy data (outliers_12m.tsv)", "date": "2026-11-11", "file": "Strategy/nukeit/2026-11-11_growth-strategy/data/tamil_competitors/outliers_12m.tsv"},
    {"id": "S29", "title": "TVS Motor Company shareholding and annual reports (primary), to read during research", "publisher": "TVS Motor Company", "date": "2026-11-14", "url": "https://www.tvsmotor.com/investors"},
    {"id": "S30", "title": "Why Noel Tata fears listing could change the 'Tata way' (Tata Trusts hold 66% of Tata Sons)", "publisher": "The Federal", "date": "2026-11-14", "url": "https://thefederal.com/category/business/noel-tata-sons-philanthropy-rbi-public-listing-262907"},
    {"id": "S31", "title": "Titan success story: how TIDCO turned ₹10 crore into nearly ₹1 lakh crore (TIDCO about 27.88% of Titan)", "publisher": "Business Today", "date": "2026-06-14", "url": "https://www.businesstoday.in/latest/corporate/story/titan-success-story-how-tidco-turned-rs10-crore-into-nearly-rs1-lakh-crore-536724-2026-06-14"},
    {"id": "S32", "title": "Titan Company shareholding pattern (primary)", "publisher": "Titan Company", "date": "2026-07-24", "url": "https://www.titancompany.in/investors/shareholding-pattern"},
    {"id": "S33", "title": "Chennai: as LPG prices rise, tea goes from about ₹12 to ₹15 and coffee from ₹15 to ₹20; about 20% of tea shops closed (association president)", "publisher": "DT Next", "date": "2026-03-20", "url": "https://www.dtnext.in/news/chennai/chennai-as-lpg-prices-rise-humble-tea-gets-pricey"},
    {"id": "S34", "title": "Amul hikes milk prices by ₹2 to ₹4 a litre from 12 Nov 2026", "publisher": "Rediff MoneyWiz via Google News", "date": "2026-11-11", "url": gnews("Amul Milk Prices Rise")},
    {"id": "S35", "title": "Aavin milk prices and Indian Oil commercial LPG prices (primary sources for the tea money map), to read during research", "publisher": "Aavin, Tamil Nadu", "date": "2026-11-14", "url": "https://aavin.tn.gov.in"},
    {"id": "S36", "title": "NukeIt channel card: our long and Short results to 11 Nov 2026 (Pepsi family map 13.3x our usual; tea-shop Short 2,61,617 views; GTA video 58,694)", "publisher": "nukeit-topic-finder references", "date": "2026-11-14", "file": ".claude/skills/nukeit-topic-finder/references/channel_card.md"},
    {"id": "S37", "title": "GTA 6 arrives at midnight on 19 November: India price ₹5,999 Standard, ₹7,499 Ultimate", "publisher": "Business Today", "date": "2026-11-04", "url": "https://www.businesstoday.in/latest/trends/photo/gta-6-arrives-at-midnight-on-19-november-india-price-preload-and-editions-565630-2026-11-04"},
    {"id": "S38", "title": "Hindu Tamil Thisai: gold fell more than ₹5,000 in 5 days", "publisher": "Hindu Tamil Thisai via Google News", "date": "2026-11-14", "url": gnews("தங்கம் விலை 5 நாளில்")},
    {"id": "S39", "title": "Reels pipeline: Reel 3, 'The wastage line on your jewellery bill' (script not written yet)", "publisher": "NukeIt research README", "date": "2026-11-11", "file": "channels/nukeit/research/README.md"},
    {"id": "S40", "title": "Polimer News: Elon Musk backs the Nvidia CEO who stepped down", "publisher": "Polimer News via Google News", "date": "2026-11-14", "url": gnews("என்விடியா")},
    {"id": "S41", "title": "RBI monetary policy meeting 2 to 4 Dec 2026 (decision 4 Dec), schedule for 2026-27", "publisher": "Reserve Bank of India", "date": "2026-03-23", "url": "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62422"},
    {"id": "S42", "title": "Biznez Stories, '1 பவுன் வித்தா, ஓனருக்கு உண்மையான லாபம் எவ்வளவு?': 24.4 lakh views on 14 Nov 2026, 11.5x the median of the channel's 20 nearest uploads (counted 11 Nov 2026)", "publisher": "YouTube", "date": "2026-11-14", "url": "https://www.youtube.com/watch?v=GuZs2XY1omo"},
    {"id": "S43", "title": "Tata Trusts (primary source for the trusts' holding in Tata Sons), to read during research", "publisher": "Tata Trusts", "date": "2026-11-14", "url": "https://www.tatatrusts.org"},
]

F0 = {"tips_or_warning_list": 0, "forecast": 0, "policy_or_politics_debate": 0, "news_peg": 0,
      "pity_or_sadness": 0, "fits_in_60_seconds": 0, "unclear": 0}
SAFE = {"political_side": False, "stock_tips": False, "fan_war": False, "defamation_risk": False, "faith_or_tragedy_risk": False}


def drv(*pairs):
    return {f"D{i + 1}": {"score": s, "why": w} for i, (s, w) in enumerate(pairs)}


def five(a, b, c, d, e):
    keys = ["buy_use_love_fear", "who_profits_3_players", "rupee_or_data_shock", "provable", "new_angle"]
    return {k: {"yes": v[0], "why": v[1]} for k, v in zip(keys, [a, b, c, d, e])}


def sit(q, s, st, t, ch, dd, pp):
    return {"question_ladder": q, "system_size": s, "stake_moments": st, "twist": t, "characters": ch, "data_density": dd, "personal_payoff": pp}


C = []

# T1 A2B
C.append({
    "id": "T1", "title": "A Hollywood Family Just Bought A2B. Why Pay ₹1,600 Crore for Sweets? | In Tamil",
    "angle": "Why a Murdoch-backed fund paid about ₹1,600 crore for a Chennai sweet shop: the money inside your sweet box, and who owns it now.",
    "route": "R1", "wallet_stake": True, "pillar": "P1", "vein": "fmcg_food_retail", "format": "long",
    "timing": {"kind": "NOW", "peg": "Bodhi Tree (James Murdoch and Uday Shankar) takes a majority stake in A2B for $180 million", "peg_date": "2026-11-12",
               "publish_by": "2026-11-28", "peg_type": "business", "status": "rising", "rise_days": 1, "peak_over_baseline": 26.98,
               "wiki_peak_views": 2266, "wiki_article": "en:Adyar_Ananda_Bhavan", "measured": True,
               "signal": "Wikipedia views 71 on 11 Nov, 440 on 12 Nov, 2,266 on 13 Nov", "source_ids": ["S5", "S10"]},
    "drivers": drv((3, "Everyone asks: why would Rupert Murdoch's son buy a Chennai sweet shop?"),
                   (2, "Many Tamil families buy A2B sweets at festivals or eat there on highway trips"),
                   (1, "Macro money: the viewer's stake is the sweet box price, not a hidden fee"),
                   (2, "Founding family, Bodhi Tree, a new board, future share buyers and you: a few players"),
                   (2, "A widely known Tamil food brand"),
                   (2, "Clear flip: your sweet shop is now a media family's investment"),
                   (2, "Pride and worry: is our Tamil brand going out?"),
                   (3, "One breath: Murdoch's son now controls A2B"),
                   (2, "A Tamil family brand that grew from one sweet shop"),
                   (3, "Founders' story plus Murdoch and Uday Shankar: named people and a turn"),
                   (0, "No action for the viewer"),
                   (2, "The deal and a later listing plan keep it in the news")),
    "flags": dict(F0, news_peg=1),
    "fit": {"five_questions": five((True, "Sweets for every Deepavali; A2B is a Tamil family name"),
                                   (True, "Founders, Bodhi Tree, its backers, new board, future share buyers"),
                                   (True, "₹1,600 crore for a sweet and snack chain [S5]"),
                                   (True, "Joint statement via Reuters; company filings at MCA"),
                                   (True, "Tamil videos are owner interviews; none asks why investors pay this much")),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "A Tamil brand everyone knows, with a who-profits deal behind it"},
    "safety": dict(SAFE, why="A business deal only; we use public statements and filings, nothing private about the family"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S12"], "why": "Deal size from the joint statement; revenue and profit from MCA filings"},
    "saturation": {"verdict": sup["T1"]["verdict"], "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": nums("T1"), "angle_overlap_max": sup["T1"]["angle_overlap_max"],
                   "why": "Top Tamil A2B videos are owner interviews and one news video; none maps why an investor pays ₹1,600 crore [S11]",
                   "source_ids": ["S11"]},
    "demand": {"level": 2,
               "evidence": [{"kind": "audience_theme", "text": "Local Tamil brands vs national giants is theme 5; the A2B stake sale was on the Tamil agenda on 14 Nov", "source_ids": ["S2"]},
                            {"kind": "news_volume", "text": "Tamil and English business news on 12 to 13 Nov", "source_ids": ["S4", "S6"]}],
               "outlier": {"multiple": 19.3, "title": "ஆபத்தில் A2B கைமாறிய ரூ.1600 கோடி? Adyar Ananda Bhavan's Journey", "channel": "KING 24x7", "date": "2026-11-13", "source_ids": ["S9"]},
               "why": "A Tamil news video on the deal got about 19x its channel's usual in one day"},
    "value": {"viewer_gets": "They learn why big money buys Tamil food brands, and what may change in the sweets they buy",
              "values": ["V1", "V5", "V6", "V8", "V9"],
              "curiosity_point": "Why would Rupert Murdoch's son pay ₹1,600 crore for a Chennai sweet shop?",
              "why_it_works": ["A Tamil video on this deal got about 19x its channel's usual in a day [S9]",
                               "Local Tamil brands against big money is a top viewer theme [S2]",
                               "Big names, a Tamil founder's story and a ₹1,600 crore number [S5]"],
              "who_profits": "The founding family sells part of its stake; Bodhi Tree bets the brand grows and lists; future share buyers pay for that growth",
              "careful": "The stake % is not public and revenue needs MCA filings; we never guess either."},
    "scope": {"sit": sit(3, 2, 1, 2, 3, 2, 1),
              "script_scope": "Founders' journey to a ₹3,000 crore value; why investors buy food brands; few public numbers; 4 turns."},
    "source_ids": ["S2", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11", "S12"],
})

# T2 Theatre
C.append({
    "id": "T2", "title": "Your Theatre Is NOT a Movie Business. It's a Popcorn Business | In Tamil",
    "angle": "Of every ₹100 of ticket money, the theatre keeps about ₹56; of every ₹100 of snacks, about ₹78 before rent. Theatres live on food, ads and fees.",
    "route": "R2", "wallet_stake": True, "pillar": "P3", "vein": "cinema_celebrity", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "Tamil families go to theatres every weekend and grumble about snack prices; Pongal releases come in January"},
    "drivers": drv((3, "Ticket ₹298, popcorn ₹153: most guess the ticket pays the theatre; the filings flip it"),
                   (2, "Most adults go to a theatre sometimes"),
                   (2, "A cost they pay knowingly, with a hidden split behind it"),
                   (3, "Producer, distributor, theatre, GST, advertisers, snack suppliers and you: a big money map"),
                   (2, "Tamil cinema is a mass passion, though no big release falls in our window"),
                   (3, "Provable flip: per rupee, the theatre keeps more from food than from films"),
                   (2, "Fair anger at ₹300 popcorn, softened by the reason"),
                   (3, "One breath: the theatre keeps ₹78 of your ₹100 popcorn, ₹56 of your ticket"),
                   (1, "An Indian angle; Chennai's Sathyam is now part of PVR INOX"),
                   (2, "Theatre owners and the single screens that closed"),
                   (1, "General awareness"),
                   (2, "Timeless with a weekly trigger")),
    "flags": dict(F0),
    "fit": {"five_questions": five((True, "Tamils love cinema and pay for tickets and snacks"),
                                   (True, "Producer, distributor, theatre, GST, advertisers, snack suppliers"),
                                   (True, "₹56 of ₹100 ticket money against ₹78 of ₹100 snack money [S17]"),
                                   (True, "PVR INOX filings on BSE and NSE"),
                                   (True, "Tamil videos ask what an owner earns; we follow the viewer's rupee")),
            "foreign_or_unknown": False, "pure_tech": False,
            "repeat_of": "Can Jana Nayagan REALLY Cross ₹1,000 Crore? (it showed a ticket split)",
            "new_angle_on_repeat": "the theatre's own money from food, ads and fees, not the film's ticket split or box office",
            "why": "A who-profits system behind something Tamils pay for every month"},
    "safety": dict(SAFE, why="No box-office fight and no film compared with another, so no fan war"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S17", "S21"], "why": "Ticket, food and film hire numbers come from PVR INOX filings"},
    "saturation": {"verdict": sup["T5"]["verdict"], "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": nums("T5"), "angle_overlap_max": sup["T5"]["angle_overlap_max"],
                   "why": "Tamil theatre videos ask what an owner earns; we follow the viewer's rupee across 6 players, a bigger system [S13]",
                   "source_ids": ["S13"]},
    "demand": {"level": 3,
               "evidence": [{"kind": "fresh_comments", "text": "On Biznez, 'சினிமா தியேட்டர் பத்தி சொல்லுங்க' (54 likes) and a second theatre request this month", "source_ids": ["S3"]},
                            {"kind": "audience_theme", "text": "How much a local business earns is theme 4; theatres are named in the requests", "source_ids": ["S2"]}],
               "outlier": {"multiple": 43.1, "title": "ஒரு Theatre ஓனர் மாதம் எவ்வளவு சம்பாதிக்கிறார்?", "channel": "Business Ragasiyam", "date": "2026-10-26", "source_ids": ["S20"]},
               "why": "Viewers ask for it, and a theatre-money video got about 43x its channel's usual"},
    "value": {"viewer_gets": "Next time they buy popcorn, they know who keeps the money and why tickets alone do not pay",
              "values": ["V1", "V2", "V5", "V7"],
              "curiosity_point": "Ticket ₹298, popcorn ₹153. Which one really keeps the theatre alive?",
              "why_it_works": ["A theatre-money video got about 43x its channel's usual [S20]",
                               "Tamil viewers keep asking for a theatre video [S3]",
                               "PVR INOX filings give the full money split [S17]"],
              "who_profits": "Film hire takes about 44 of every ₹100 of ticket money; snack raw cost about 21 of every ₹100 of snacks; the rest pays rent, staff and profit",
              "careful": "These are PVR INOX numbers; single-screen Tamil Nadu theatres differ, and we say so."},
    "scope": {"sit": sit(3, 3, 2, 3, 1, 3, 2),
              "script_scope": "One ticket and one popcorn, rupee by rupee; 10+ filed numbers; flip: food pays, not films; 5 turns."},
    "source_ids": ["S2", "S3", "S13", "S17", "S18", "S19", "S20", "S21"],
})

# T3 Bank insurance
C.append({
    "id": "T3", "title": "Your Bank Is NOT Just a Bank. It's an Insurance Shop | In Tamil",
    "angle": "Banks push insurance with loans because they earn a cut: on loan-linked cover, payouts went up to 45%. IRDAI now plans a 2 to 2.5% cap.",
    "route": "R2", "wallet_stake": True, "pillar": "P3", "vein": "money_systems", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "People take loans and get pushed policies at the bank every week; IRDAI's cap plan is the hook"},
    "drivers": drv((3, "Why is the bank so keen to sell me insurance? Most guess 'targets'; few know the cut"),
                   (2, "Most adults with a bank account or a loan meet this"),
                   (3, "A cost they pay without knowing, plus who pockets it"),
                   (3, "Bank, insurer, staff targets, regulator and you: a multi-player machine"),
                   (2, "Banks are a familiar daily service"),
                   (2, "Clear flip: the friendly advice is a sale with a big commission"),
                   (3, "Fair anger the regulator's own paper supports"),
                   (2, "Up to 45% on loan cover is a fact people forward"),
                   (0, "No pride angle"),
                   (1, "A faceless institution"),
                   (3, "A rupee decision soon: the next loan with bundled cover"),
                   (2, "Timeless; the IRDAI cap keeps it in the news")),
    "flags": dict(F0),
    "fit": {"five_questions": five((True, "Every Tamil family has a bank account; many take gold or home loans"),
                                   (True, "Bank, insurer, staff, regulator, the customer"),
                                   (True, "Up to 45% paid out on loan-linked cover [S22]"),
                                   (True, "IRDAI paper and bank annual reports"),
                                   (True, "Tamil videos warn or review products; none maps the commission money")),
            "foreign_or_unknown": False, "pure_tech": False,
            "repeat_of": "The Truth About Banks Nobody Explains",
            "new_angle_on_repeat": "the insurance banks sell you and the commission they earn, not how banks create money",
            "why": "A hidden who-profits system inside a daily wallet object"},
    "safety": dict(SAFE, why="We cite IRDAI and filings, name no staff, and give no product or stock advice"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S23"], "why": "Caps and current payouts come from IRDAI's consultation paper"},
    "saturation": {"verdict": sup["T4"]["verdict"], "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": nums("T4"), "angle_overlap_max": sup["T4"]["angle_overlap_max"],
                   "why": "Few Tamil videos and none over 1 lakh; they warn or review products, none maps the commission [S14]",
                   "source_ids": ["S14"]},
    "demand": {"level": 2,
               "evidence": [{"kind": "audience_theme", "text": "Banks and mis-selling (theme 7) and insurance commissions (theme 20) are Tamil viewer themes", "source_ids": ["S2"]},
                            {"kind": "reddit", "text": "r/personalfinanceindia threads on bank mis-selling, Oct 2026, from the listening study", "source_ids": ["S2"]}],
               "outlier": None,
               "why": "Two kinds of asks; no Tamil outlier found"},
    "value": {"viewer_gets": "Next time a bank pushes a policy with a loan, they know the cut and can ask the right question",
              "values": ["V1", "V2", "V3", "V7", "V11"],
              "curiosity_point": "Why is your bank manager so eager to sell you insurance with your loan?",
              "why_it_works": ["Loan cover paid sellers up to 45% before IRDAI's cap plan [S22]",
                               "Bank mis-selling is a Tamil viewer theme [S2]",
                               "Few Tamil videos explain it, and none passed 1 lakh views [S14]"],
              "who_profits": "The bank earns a commission from the insurer, staff earn target rewards, the insurer gets the premium; the borrower pays for cover chosen for them",
              "careful": "The caps are a proposal, not law yet; we say that and give no product advice."},
    "scope": {"sit": sit(3, 3, 3, 2, 1, 3, 3),
              "script_scope": "One loan with bundled cover, rupee by rupee; bank-wise numbers; flip: advice is a sale; 5 turns."},
    "source_ids": ["S2", "S14", "S22", "S23"],
})

# T4 Tata
C.append({
    "id": "T4", "title": "Tata Is NOT Owned by a Billionaire. Charity Trusts Own 66% | In Tamil",
    "angle": "Every Tata salt, tea and Tanishq rupee feeds Tata Sons, 66% owned by charity trusts. Listing it may change who profits; Tamil Nadu owns a slice of Titan.",
    "route": "R2", "wallet_stake": True, "pillar": "P1", "vein": "other", "format": "long",
    "timing": {"kind": "NOW", "peg": "Noel Tata says listing Tata Sons may put profit before charity", "peg_date": "2026-11-14",
               "publish_by": "2026-11-28", "peg_type": "business", "status": "past_peak", "days_since_peak": 15,
               "share_of_peak_today": 0.51, "day2_share": 0.54, "rise_days": 1, "peak_over_baseline": 1.88,
               "wiki_peak_views": 1275, "wiki_article": "en:Tata_Sons", "measured": True,
               "signal": "Wikipedia peak 29 Oct; data runs to 13 Nov, so the 14 Nov remark is not in the curve yet",
               "source_ids": ["S10", "S30"]},
    "drivers": drv((3, "Who owns Tata? Most guess the Tata family; the answer is charity trusts"),
                   (3, "Tata salt, tea, Tanishq, Titan watches: almost every Tamil home"),
                   (1, "Macro money; no hidden fee on the viewer"),
                   (3, "Trusts, Tata Sons, listed firms, the Mistry family, Tamil Nadu's TIDCO and you"),
                   (2, "Widely known daily brands"),
                   (3, "Provable flip: charity trusts, not a billionaire, own most of Tata"),
                   (1, "Mild interest"),
                   (3, "One breath: charity trusts own 66% of Tata Sons"),
                   (2, "Tamil angle: Tamil Nadu's TIDCO built Titan with Tata"),
                   (3, "Noel Tata, the chairman and the old Mistry fight: named people and conflict"),
                   (0, "No action for the viewer"),
                   (2, "The listing fight stays in the news")),
    "flags": dict(F0, news_peg=1),
    "fit": {"five_questions": five((True, "Tata salt, tea and Tanishq are in most Tamil homes"),
                                   (True, "Trusts, Tata Sons, listed firms, minority owners, TIDCO"),
                                   (True, "66% of Tata Sons held by charity trusts [S30]"),
                                   (True, "Shareholding filings and the trusts' own pages"),
                                   (True, "Tamil videos cover board fights; none follows your salt rupee to the trusts")),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "A hidden owner behind brands Tamils use daily, with a Tamil Nadu twist"},
    "safety": dict(SAFE, why="We take no side in the board fight and give no stock view"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S32", "S43"], "why": "Holdings come from shareholding filings and the trusts"},
    "saturation": {"verdict": sup["T6"]["verdict"], "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": nums("T6"), "angle_overlap_max": sup["T6"]["angle_overlap_max"],
                   "why": "Tamil Tata videos cover the board fight and history; none follows a Tata rupee to the trusts and TIDCO [S15]",
                   "source_ids": ["S15"]},
    "demand": {"level": 1,
               "evidence": [{"kind": "audience_theme", "text": "Who owns what (brand family maps) is theme 11; our Pepsi family map got 13.3x our usual", "source_ids": ["S2", "S36"]},
                            {"kind": "news_volume", "text": "Listing news on 14 Nov", "source_ids": ["S30"]}],
               "outlier": None, "why": "One ask kind; no Tamil outlier found (a big Tata video was a dubbed English channel)"},
    "value": {"viewer_gets": "They learn who really earns when they buy Tata products, and why Tamil Nadu owns part of Titan",
              "values": ["V1", "V2", "V5", "V6", "V8"],
              "curiosity_point": "You buy Tata salt every month. Who actually gets the profit?",
              "why_it_works": ["'Who owns what' maps are a top Tamil theme; our Pepsi map got 13x [S36]",
                               "Tata products sit in almost every Tamil home",
                               "The listing fight is live news this week [S30]"],
              "who_profits": "Profits flow from Tata firms to Tata Sons; about 66% of its dividends go to Tata Trusts; TIDCO gets Titan dividends for Tamil Nadu",
              "careful": "TIDCO's 27.88% is from one report; we check Titan's filing and take no side in the fight."},
    "scope": {"sit": sit(3, 3, 1, 3, 3, 3, 2),
              "script_scope": "One Tata salt packet to the trusts; 10+ filed numbers; twist: TN's slice of Titan; 5 turns."},
    "source_ids": ["S2", "S10", "S15", "S30", "S31", "S32", "S36", "S43"],
})

# T5 Tea
C.append({
    "id": "T5", "title": "Milk Went Up Again. So Who Really Earns From Your ₹15 Tea? | In Tamil",
    "angle": "Follow ₹15 of Chennai tea: the milk company, the gas cylinder, the tea brand, sugar, rent and the tea master. Why about 1 in 5 shops shut when LPG rose.",
    "route": "R1", "wallet_stake": True, "pillar": "P3", "vein": "local_business_earnings", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "Tamil Nadu drinks tea every day; milk and LPG prices keep moving"},
    "drivers": drv((2, "A clear question viewers can guess at"),
                   (3, "Almost everyone, every day"),
                   (2, "A cost they pay knowingly"),
                   (3, "Milk firm, gas company, tea brand, sugar mill, landlord, shop: 6 players"),
                   (2, "A daily object, not a passion peak"),
                   (2, "Clear flip: the shop earns little; suppliers earn more"),
                   (2, "Sympathy for the tea master, fair anger at costs"),
                   (2, "A good fact to retell"),
                   (2, "Tamil tea kadai culture"),
                   (2, "A named tea shop owner and his day"),
                   (1, "General awareness"),
                   (2, "Timeless with a daily trigger")),
    "flags": dict(F0),
    "fit": {"five_questions": five((True, "Tea every day"),
                                   (True, "Milk firm, gas company, tea brand, sugar, landlord"),
                                   (True, "Tea from ₹12 to ₹15; about 20% of shops shut [S33]"),
                                   (True, "Aavin and Indian Oil price lists, a real shop bill"),
                                   (True, "Not how to start a tea shop; who earns from your cup")),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "A money map behind the most common thing Tamils buy"},
    "safety": dict(SAFE, why="Prices only; no brand named as cheating"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S35"], "why": "Milk and LPG prices are on official price lists"},
    "saturation": {"verdict": sup["T2"]["verdict"], "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": nums("T2"), "angle_overlap_max": sup["T2"]["angle_overlap_max"],
                   "why": "Many 'start a tea shop' videos this year; a 'tea shop hidden truths' video may overlap, so not clearly new [S16]",
                   "source_ids": ["S16"]},
    "demand": {"level": 1,
               "evidence": [{"kind": "audience_theme", "text": "Price rise from milk to cylinder (theme 2) and shop earnings (theme 4)", "source_ids": ["S2"]},
                            {"kind": "news_volume", "text": "Milk up ₹2 to ₹4 a litre from 12 Nov", "source_ids": ["S34"]}],
               "outlier": None, "why": "One ask kind; no outlier checked"},
    "value": {"viewer_gets": "They see where each rupee of their tea goes, and why prices jump after milk and gas hikes",
              "values": ["V1", "V2", "V5", "V9"],
              "curiosity_point": "Your tea went from ₹12 to ₹15. So why did 1 in 5 tea shops still shut?",
              "why_it_works": ["Price rise from milk to cylinder is a top Tamil theme [S2]",
                               "Our tea-shop Short got 2.6 lakh views [S36]",
                               "Milk rose up to ₹4 a litre on 12 Nov [S34]"],
              "who_profits": "Milk, gas and tea powder firms take most of the ₹15; rent and wages take the rest; the shop keeps a thin slice",
              "careful": "Costs vary by street; we show one real shop's bill and say it is one example."},
    "scope": {"sit": sit(2, 3, 2, 2, 2, 2, 2),
              "script_scope": "One Chennai tea shop's day, cup by cup; 8 checkable costs; flip: suppliers earn more; 4 turns."},
    "source_ids": ["S2", "S16", "S33", "S34", "S35", "S36"],
})
# fix: the tea saturation source is S16? No: S16 is TVS. Corrected below.

# T6 TVS
C.append({
    "id": "T6", "title": "This One Family Controls Your Bike, Its Loan and Its Tyres | In Tamil",
    "angle": "TVS bikes, TVS Credit loans, TVS tyres, Sundaram brakes, TAFE tractors: one Tamil family's map, now split by a father-daughter dispute.",
    "route": "R1", "wallet_stake": True, "pillar": "P1", "vein": "autos", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "TVS bikes are on every Tamil street; the family dispute keeps coming back to the news"},
    "drivers": drv((2, "A clear question: is one family behind my bike and my loan?"),
                   (2, "Most adults ride or own a two-wheeler"),
                   (2, "Loan interest and spares: costs they pay knowingly"),
                   (3, "Bike maker, finance arm, tyre and brake firms, tractor firm: a family machine"),
                   (2, "A widely known daily brand"),
                   (2, "Clear flip: one family, many bills"),
                   (1, "Mild interest"),
                   (3, "One breath: one Tamil family earns from your bike, its loan and its tyres"),
                   (3, "Tamil pride: a Madurai bus service to a global bike maker"),
                   (3, "Named family members and a live dispute"),
                   (0, "No action for the viewer"),
                   (2, "Timeless with a news trigger")),
    "flags": dict(F0),
    "fit": {"five_questions": five((True, "TVS bikes and mopeds across Tamil Nadu"),
                                   (True, "Bike maker, finance arm, tyre, brake, tractor firms"),
                                   (True, "A family empire worth lakhs of crores [S27]"),
                                   (True, "Exchange filings and annual reports [S29]"),
                                   (True, "A 'who profits from your bike' map, not only the feud")),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "A Tamil Nadu 'one family controls' map, the mould that gave us 13x"},
    "safety": dict(SAFE, why="Live family dispute: only filings and public statements, no side taken"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S29"], "why": "Holdings and revenue are in exchange filings"},
    "saturation": {"verdict": sup["T3"]["verdict"], "method": "youtube_supply", "angle_fresh": False, "angle_clearly_new": False,
                   "numbers": nums("T3"), "angle_overlap_max": sup["T3"]["angle_overlap_max"],
                   "why": "10 Tamil videos over 1 lakh this year; Polimer (9 lakh) and Bisbo (7.7 lakh) already told the empire and the feud",
                   "source_ids": ["S16"]},
    "demand": {"level": 2,
               "evidence": [{"kind": "audience_theme", "text": "Who owns what (brand family maps) is theme 11", "source_ids": ["S2"]}],
               "outlier": {"multiple": 71.09, "title": "TVS Motor Success Story | How TVS Built a Global Two-Wheeler Empire", "channel": "The Leader mindset", "date": "2026-10-11", "source_ids": ["S28"]},
               "why": "A TVS story got 71x its channel's usual; family maps are a viewer theme"},
    "value": {"viewer_gets": "They see one Tamil family behind the bike, the loan and the tyres they pay for",
              "values": ["V1", "V2", "V5", "V6", "V9"],
              "curiosity_point": "You bought a TVS bike on a loan. Did the same family earn twice?",
              "why_it_works": ["'This one family controls' made our Pepsi video 13x our usual [S36]",
                               "A TVS story got 71x its channel's usual this year [S28]",
                               "TVS bikes are on every Tamil street"],
              "who_profits": "The bike maker, its finance arm and the group's parts makers each take a cut of one purchase",
              "careful": "The family dispute is live; we take no side and use only filings and public statements."},
    "scope": {"sit": sit(3, 3, 2, 2, 3, 3, 2),
              "script_scope": "TVS empire map, firm by firm; 10+ filed numbers; twist: one family, many bills; 5 turns."},
    "source_ids": ["S2", "S16", "S27", "S28", "S29", "S36"],
})

# T7 Recharge
C.append({
    "id": "T7", "title": "Your ₹299 Recharge Is NOT All Airtel's Money | In Tamil",
    "angle": "Follow ₹299 of a recharge: GST, licence fee, spectrum payments, tower rent and the company. Why Airtel's founder says ₹350 a month is fair.",
    "route": "R2", "wallet_stake": True, "pillar": "P3", "vein": "money_systems", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "Every phone user recharges every month; tariff hike talk is back (12 Nov)"},
    "drivers": drv((2, "A clear question viewers can guess at"),
                   (3, "Almost everyone, every month"),
                   (3, "A cost they pay without knowing the split, plus who pockets it"),
                   (3, "Government, telecom firm, tower firms, spectrum, you"),
                   (2, "A daily service"),
                   (2, "Clear flip: a big slice goes to the state, not the company"),
                   (2, "Worry about the next hike"),
                   (2, "A good fact to retell"),
                   (0, "No pride angle"),
                   (1, "A faceless company"),
                   (2, "One clear action: pick the plan you use"),
                   (2, "Timeless; hike talk keeps it alive")),
    "flags": dict(F0),
    "fit": {"five_questions": five((True, "Everyone recharges"),
                                   (True, "Government, telecom firm, tower firms"),
                                   (True, "₹271 a user now, ₹350 asked for [S25]"),
                                   (True, "Airtel results and DoT rules"),
                                   (True, "Not 'which plan is best'; who gets your ₹299")),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "A who-profits split inside a monthly wallet object"},
    "safety": dict(SAFE, why="No hike is announced; we do not predict one"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S26"], "why": "Revenue per user and levies are in Airtel's results"},
    "saturation": {"verdict": "NOT CHECKED", "method": "not_checked", "angle_fresh": True, "angle_clearly_new": False,
                   "why": "Not checked: the 12 YouTube searches a day were used on 6 other ideas"},
    "demand": {"level": 1,
               "evidence": [{"kind": "audience_theme", "text": "'Free first, pay later' (theme 6) and telecom prices (theme 21)", "source_ids": ["S2"]},
                            {"kind": "news_volume", "text": "Airtel founder's tariff remarks, 12 to 13 Nov", "source_ids": ["S24"]}],
               "outlier": None, "why": "One ask kind; no outlier checked"},
    "value": {"viewer_gets": "They see how much of each recharge goes to the government and towers, before any hike",
              "values": ["V1", "V2", "V5", "V11"],
              "curiosity_point": "You pay ₹299. How much of it does Airtel actually keep?",
              "why_it_works": ["Airtel's founder says ₹10 to ₹12 a day is affordable [S24]",
                               "'Free first, pay later' is a top Tamil comment theme [S2]",
                               "Everyone recharges every month"],
              "who_profits": "GST and licence fees go to the government, tower firms take rent, the telecom firm keeps the rest",
              "careful": "No hike is announced; we never predict one and use filed numbers only."},
    "scope": {"sit": sit(2, 3, 2, 2, 1, 3, 2),
              "script_scope": "One ₹299 recharge split 6 ways; filed numbers; flip: the state's share; 4 turns."},
    "source_ids": ["S2", "S24", "S25", "S26"],
})

# T8 GTA 6
C.append({
    "id": "T8", "title": "GTA 6 Costs About ₹76,000 to Play in India. Who Gets the Money? | In Tamil",
    "angle": "A ₹5,999 game needs a console near ₹70,000: follow the money to Sony, Rockstar, the government's taxes and the shop, in launch month.",
    "route": "R3", "wallet_stake": True, "pillar": "P4", "vein": "other", "format": "long",
    "timing": {"kind": "NOW", "peg": "GTA 6 launches worldwide on 19 Nov 2026", "peg_date": "2026-11-19", "publish_by": "2026-11-28",
               "peg_type": "film", "status": "scheduled_ahead", "wiki_peak_views": 74974, "rise_days": 2,
               "wiki_article": "en:Grand_Theft_Auto_VI", "measured": True, "source_ids": ["S37", "S10"]},
    "drivers": drv((2, "A clear question gamers can guess at"),
                   (1, "One segment: gamers"),
                   (2, "A cost they pay knowingly"),
                   (3, "Sony, Rockstar, Take-Two, government taxes, the shop"),
                   (2, "A known launch with a big buzz"),
                   (2, "Clear flip: the console, not the game, is the real cost"),
                   (1, "Mild interest"),
                   (2, "A good fact to retell"),
                   (0, "No pride angle"),
                   (1, "Companies, no single hero"),
                   (2, "A buy-or-wait decision"),
                   (1, "The launch is 9 days before we publish")),
    "flags": dict(F0, news_peg=1),
    "fit": {"five_questions": five((True, "Young viewers buy games"),
                                   (True, "Sony, Rockstar, Take-Two, tax, the shop"),
                                   (True, "About ₹76,000 to play one game [S37]"),
                                   (True, "PlayStation India prices"),
                                   (True, "Total cost and who gets it, not the pricing tricks")),
            "foreign_or_unknown": False, "pure_tech": False,
            "repeat_of": "The Genius Business Strategy Behind GTA 6",
            "new_angle_on_repeat": "the full cost to play in India and who gets each rupee",
            "why": "A world launch with an Indian price tag"},
    "safety": dict(SAFE, why="No stock tips (our GTA video had to cut them)"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S37"], "why": "Store prices are public"},
    "saturation": {"verdict": "NOT CHECKED", "method": "not_checked", "angle_fresh": False, "angle_clearly_new": False,
                   "why": "Not checked: the daily YouTube search cap was used on 6 other ideas"},
    "demand": {"level": 0, "evidence": [], "outlier": None, "why": "No fresh asks found this run"},
    "value": {"viewer_gets": "They see the real cost of a game launch and who earns from it",
              "values": ["V1", "V5", "V11"],
              "curiosity_point": "The game is ₹5,999. Why does playing it cost ₹76,000?",
              "why_it_works": ["Our GTA video got 3.9x our usual [S36]", "Launch week buzz is huge [S10]"],
              "who_profits": "Sony takes the console margin and a store cut; Rockstar and Take-Two get the game; the government takes GST and duty",
              "careful": "Only gamers pay for this; a sequel must not repeat our pricing-trick video."},
    "scope": {"sit": sit(2, 3, 2, 2, 1, 3, 2),
              "script_scope": "Console plus game, rupee by rupee; store prices; flip: the console is the cost; 4 turns."},
    "source_ids": ["S10", "S36", "S37"],
})

# T9 Gold bill (notable drop: in our reels pipeline)
C.append({
    "id": "T9", "title": "Gold Fell ₹5,000. So Why Didn't Your Jewellery Bill Fall? | In Tamil",
    "angle": "When gold falls, the jewellery bill barely moves: wastage, making charge and GST keep the shop's cut safe.",
    "route": "R1", "wallet_stake": True, "pillar": "P3", "vein": "money_systems", "format": "long",
    "timing": {"kind": "NOW", "peg": "Gold fell by more than ₹5,000 in 5 days", "peg_date": "2026-11-14", "publish_by": "2026-11-28",
               "peg_type": "business", "status": "rising", "measured": False, "signal": "Tamil news count only; no curve measured", "source_ids": ["S38"]},
    "drivers": drv((3, "Gold fell; why did my bill not fall?"), (3, "Almost every Tamil family buys gold"),
                   (3, "Wastage and making charges paid without seeing them"), (3, "Jeweller, refiner, hallmark centre, GST, you"),
                   (3, "Gold in wedding season"), (2, "A price fall is not a cheaper bill"), (2, "Fair anger"),
                   (2, "A forwardable fact"), (0, "No pride angle"), (1, "No single hero"), (2, "Read the bill line by line"),
                   (2, "Gold stays in the news")),
    "flags": dict(F0, news_peg=1),
    "fit": {"five_questions": five((True, "Gold"), (True, "Jeweller, refiner, GST, hallmark centre"), (True, "₹5,000 fall [S38]"),
                                   (True, "BIS and GST rules"), (False, "Reel 3 in our pipeline already tells the wastage line [S39]")),
            "foreign_or_unknown": False, "pure_tech": False,
            "repeat_of": "Reel 3 in our pipeline: the 'wastage' line on your jewellery bill",
            "new_angle_on_repeat": None,
            "why": "Top viewer theme, but our own reel already covers the reveal"},
    "safety": dict(SAFE, why="No forecast of the gold price"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S38"], "why": "BIS and GST rules"},
    "saturation": {"verdict": "NOT CHECKED", "method": "not_checked", "angle_fresh": False, "angle_clearly_new": False,
                   "why": "Not checked: it fails Step 1"},
    "demand": {"level": 3,
               "evidence": [{"kind": "audience_theme", "text": "Gold and the jewellery bill is the top theme (205 comments, 2,272 likes)", "source_ids": ["S2"]},
                            {"kind": "fresh_comments", "text": "Gold bill questions on Biznez and Boss Wallah this run (100 comments, 435 likes)", "source_ids": ["S3"]}],
               "outlier": {"multiple": 11.5, "title": "1 பவுன் வித்தா, ஓனருக்கு உண்மையான லாபம் எவ்வளவு?", "channel": "Biznez Stories", "date": "2026-10-20", "source_ids": ["S42"]},
               "why": "The biggest demand of the week"},
    "value": {"viewer_gets": "They can read the jewellery bill and ask for wastage in rupees",
              "values": ["V1", "V2", "V3", "V11"],
              "curiosity_point": "Gold fell ₹5,000. Then why is your bill almost the same?",
              "why_it_works": ["Gold is the top thing Tamil viewers ask about [S2]"],
              "who_profits": "The jeweller's wastage and making charge, plus GST on both, sit on top of the gold price",
              "careful": "Make Reel 3 now while gold is in the news; do not repeat it as a long video."},
    "scope": {"sit": sit(3, 3, 3, 2, 1, 3, 3), "script_scope": "Story of one bill, line by line; checkable numbers; 5 turns."},
    "source_ids": ["S2", "S3", "S38", "S39", "S42"],
})

# T10 Nvidia CEO (notable drop: world trend, no Tamil wallet)
C.append({
    "id": "T10", "title": "Why Did Nvidia's CEO Step Down? The AI Chip King's Story | In Tamil",
    "angle": "The world's biggest chip company changes its boss amid a China spy row; no Indian or Tamil wallet stake.",
    "route": "R3", "wallet_stake": False, "pillar": "none", "vein": "tech_startups", "format": "long",
    "timing": {"kind": "NOW", "peg": "Nvidia's CEO steps down; successor talks reported", "peg_date": "2026-11-14", "publish_by": "2026-11-28",
               "peg_type": "person", "status": "rising", "measured": False, "signal": "news count only", "source_ids": ["S40"]},
    "drivers": drv((2, "Why did he quit?"), (0, "Foreign and abstract for Tamil viewers"), (0, "No viewer money"),
                   (1, "One company's board"), (1, "Known to tech fans"), (1, "Mild surprise"), (1, "Mild interest"),
                   (1, "Specialist fact"), (0, "No pride angle"), (3, "A named person and a dramatic turn"),
                   (0, "No action"), (0, "A one-week shock")),
    "flags": dict(F0, news_peg=1),
    "fit": {"five_questions": five((False, "Tamils do not buy Nvidia chips directly"), (False, "No who-profits system for the viewer"),
                                   (False, "No rupee shock"), (True, "Company statements"), (True, "New news")),
            "foreign_or_unknown": True, "pure_tech": True, "repeat_of": None, "new_angle_on_repeat": None,
            "why": "The week's biggest world business story, but pure tech with no Tamil wallet stake"},
    "safety": dict(SAFE, why="Spy allegations are unproven; we would not repeat them"),
    "data": {"core_numbers_checkable": False, "primary_source_ids": [], "why": "Mostly reports, few filed numbers"},
    "saturation": {"verdict": "NOT CHECKED", "method": "not_checked", "angle_fresh": False, "angle_clearly_new": False, "why": "Not checked: it fails Step 1"},
    "demand": {"level": 0, "evidence": [], "outlier": None, "why": "No Tamil asks found"},
    "value": {"viewer_gets": "Tech gossip with no use for their money", "values": ["V10"],
              "curiosity_point": "Why did the AI chip king step down?", "why_it_works": ["Big world news this week [S40]"],
              "who_profits": "Nvidia's shareholders and its next CEO", "careful": "Unproven allegations; no Tamil stake."},
    "scope": {"sit": sit(1, 1, 0, 2, 3, 1, 0), "script_scope": "One CEO's exit; few checkable numbers; not enough for 10 minutes."},
    "source_ids": ["S40"],
})

# corrections: saturation source ids per topic (S13 theatre, S14 bank, S15 Tata, S16 TVS); tea has its own supply source
sources.append({"id": "S44", "title": sup_title("T2"), "publisher": "youtube_supply.py", "date": "2026-11-14", "url": ytq(sup["T2"]["query"])})
for c in C:
    if c["id"] == "T5":
        c["saturation"]["source_ids"] = ["S44"]
        c["saturation"]["why"] = c["saturation"]["why"].replace("[S16]", "[S44]")
        c["source_ids"] = ["S2", "S33", "S34", "S35", "S36", "S44"]
# fix titles of supply sources (S13..S16 were made from the wrong supply ids for some)
fix = {"S13": "T5", "S14": "T4", "S15": "T6", "S16": "T3"}
for s in sources:
    if s["id"] in fix:
        s["title"] = sup_title(fix[s["id"]])
        s["url"] = ytq(sup[fix[s["id"]]]["query"])

doc = {
    "schema": "nukeit-topic-finder/candidates v1",
    "run_date": "2026-11-14", "job": "A", "mode": "CODE_LIVE", "lead_days": 14,
    "routes_checked": {
        "R1": {"ideas": 8, "note": ""},
        "R2": {"ideas": 10, "note": ""},
        "R3": {"ideas": 6, "note": "World stories this week (Nvidia CEO, Microsoft outage, US rates) had no Tamil wallet stake except GTA 6"},
    },
    "listening": {
        "youtube_comments": "read 987 comments on 12 recent videos (NukeIt, Epaphra, Money Pechu, A2D, Boss Wallah, Biznez, Paisa) on 14 Nov 2026; Mr.Tamilan not reached (12-video cap)",
        "reddit": "r/Chennai read; r/TamilNadu gave HTTP 429, so Reddit stopped (2 of 4 feeds not read)",
        "instagram": "skipped: needs Apify (paid); the user was not asked in this test run",
        "trends_news": "Google Trends India and Tamil Nadu, Google News (6 feeds) on 14 Nov 2026; Wikipedia curves for 4 articles",
    },
    "next_peg": {"date": "2026-12-04", "name": "RBI policy decision (EMIs), 4 Dec 2026", "source_ids": ["S41"]},
    "sources": sources,
    "candidates": C,
}
out = RUN / "candidates.json"
out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out, len(C), "candidates", len(sources), "sources")

# ---- A12: three independent checks per GO pick (added after the first scoring) ----
more = [
    {"id": "S45", "title": "IRDAI's commission caps: commission on loan-linked credit life rose from 5% to 28% in two years, about 45% with other payouts; proposed cap as low as 2%", "publisher": "PolicyCircle", "date": "2026-09-28", "url": "https://www.policycircle.org/industry/irdais-commission-caps-insurance/"},
    {"id": "S46", "title": "Irdai's draft distribution norms could put insurance volumes at risk (credit life: 2% proposed against 28% now)", "publisher": "Business Standard", "date": "2026-09-24", "url": "https://www.business-standard.com/finance/insurance/irdai-s-draft-distribution-norms-could-put-insurance-volumes-at-risk-126092401304_1.html"},
    {"id": "S47", "title": "Who controls Tata Sons: why Tata Trusts' 66% stake does not tell the whole story", "publisher": "Business Today", "date": "2026-09-22", "url": "https://businesstoday.in/latest/corporate/story/who-controls-tata-sons-why-tata-trusts-66-stake-does-not-tell-the-whole-story-557097-2026-09-22"},
    {"id": "S48", "title": "Tata Trusts vs shareholders: who really controls the Tata Group (Trusts about 66%, SP Group about 18.4%)", "publisher": "Upstox", "date": "2026-11-14", "url": "https://upstox.com/learning-center/ipo/tata-trusts-vs-shareholders-who-really-controls-the-tata-group/article-1552/"},
    {"id": "S49", "title": "PVR INOX Q2 ad revenue up 4.3% to ₹131 crore; average ticket ₹298, food spend per head ₹153", "publisher": "BestMediaInfo", "date": "2026-10-29", "url": "https://bestmediainfo.com/mediainfo/mediainfo-marketing/pvr-inox-q2-ad-revenue-up-43-to-rs-131-crore-12763825"},
]
doc["sources"].extend(more)
for c in doc["candidates"]:
    if c["id"] == "T3":
        c["angle"] = ("Lenders push life cover with loans because they earn a cut: about 28% commission, about 45% with other payouts. "
                      "IRDAI plans a cap near 2%.")
        c["drivers"]["D8"]["why"] = "About 28% commission on loan cover (45% with extras) is a fact people forward"
        c["fit"]["five_questions"]["rupee_or_data_shock"]["why"] = "About 28% commission on loan cover, 45% with extras [S45]"
        c["value"]["why_it_works"][0] = "Lenders got about 28% commission on loan cover, 45% with extras [S45]"
        c["value"]["careful"] = "Caps are a proposal; the 45% includes extras and NBFCs; we say both and give no advice."
        c["source_ids"] = sorted(set(c["source_ids"]) | {"S45", "S46"}, key=lambda s: int(s[1:]))
    if c["id"] == "T4":
        c["source_ids"] = sorted(set(c["source_ids"]) | {"S47", "S48"}, key=lambda s: int(s[1:]))
    if c["id"] == "T2":
        c["source_ids"] = sorted(set(c["source_ids"]) | {"S49"}, key=lambda s: int(s[1:]))
out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print("A12 update written", len(doc["sources"]), "sources")
