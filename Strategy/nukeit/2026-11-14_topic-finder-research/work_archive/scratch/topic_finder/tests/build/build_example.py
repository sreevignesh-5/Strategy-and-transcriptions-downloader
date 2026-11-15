"""One-off: write assets/candidates_example.json (2 GO, 1 MAYBE, 2 dropped; all 3 routes; one Short).
Outlier numbers come from research/tamil_longform_all.csv (counted 11 Nov 2026); T1's supply numbers from a live
youtube_supply.py run on 14 Nov 2026. Timing curve inputs are illustrative (measured: false)."""
import json
SK = "<repo>/.claude/skills/nukeit-topic-finder"


def D(*pairs):
    return {f"D{i+1}": {"score": s, "why": w} for i, (s, w) in enumerate(pairs)}


def F(**kw):
    base = {k: 0 for k in ["tips_or_warning_list", "forecast", "policy_or_politics_debate", "news_peg", "pity_or_sadness",
                           "fits_in_60_seconds", "unclear"]}
    base.update(kw)
    return base


def Q(why_all, **no):
    keys = ["buy_use_love_fear", "who_profits_3_players", "rupee_or_data_shock", "provable", "new_angle"]
    return {k: {"yes": k not in no, "why": no.get(k, why_all[i])} for i, k in enumerate(keys)}


SAFE = {"political_side": False, "stock_tips": False, "fan_war": False, "defamation_risk": False, "faith_or_tragedy_risk": False}


def sit(*v):
    keys = ["question_ladder", "system_size", "stake_moments", "twist", "characters", "data_density", "personal_payoff"]
    return dict(zip(keys, v))


GOLD_TA = "\u0ba4\u0b99\u0bcd\u0b95\u0bae\u0bcd"
BIZNEZ_TITLE = ("1 \u0baa\u0bb5\u0bc1\u0ba9\u0bcd \u0bb5\u0bbf\u0ba4\u0bcd\u0ba4\u0bbe, \u0b93\u0ba9\u0bb0\u0bc1\u0b95\u0bcd\u0b95\u0bc1 "
                "\u0b89\u0ba3\u0bcd\u0bae\u0bc8\u0baf\u0bbe\u0ba9 \u0bb2\u0bbe\u0baa\u0bae\u0bcd \u0b8e\u0bb5\u0bcd\u0bb5\u0bb3\u0bb5\u0bc1?")

sources = [
    {"id": "S1", "title": f"Tamil news search for gold ({GOLD_TA}), last 7 days: gold fell below \u20b913,000 a gram on 12 to 13 Nov",
     "publisher": "Google News RSS", "date": "2026-11-14",
     "url": "https://news.google.com/rss/search?q=%E0%AE%A4%E0%AE%99%E0%AF%8D%E0%AE%95%E0%AE%AE%E0%AF%8D+when:7d&hl=ta&gl=IN&ceid=IN:ta"},
    {"id": "S2", "title": ("Listening study: 4,008 viewer comments on 39 Tamil YouTube videos, plus Reddit and Google News; "
                           "the 25 themes Tamil viewers want explained"),
     "publisher": "NukeIt topic finder research (report 04)", "date": "2026-11-14", "file": "topic_finder research, 04_listening.md"},
    {"id": "S3", "title": f"Biznez Stories, '{BIZNEZ_TITLE}': 22 lakh views, 11.5x the median of the channel's 20 nearest uploads (counted 11 Nov 2026)",
     "publisher": "YouTube", "date": "2026-11-11", "url": "https://www.youtube.com/watch?v=GuZs2XY1omo"},
    {"id": "S4", "title": "ET Tamil, Airtel's new calls-only recharge plans: 18,000 views, 2.8x the channel's usual (counted 11 Nov 2026)",
     "publisher": "YouTube", "date": "2026-11-11", "url": "https://www.youtube.com/watch?v=HY3pgYPPluA"},
    {"id": "S5", "title": ("Boss Wallah (Tamil), 'Amazon Flipkart Sale, Don't Buy Before Watching! 10 Shopping Mistakes': "
                           "2.45 lakh views, 7.2x the channel's usual (counted 11 Nov 2026)"),
     "publisher": "YouTube", "date": "2026-11-11", "url": "https://www.youtube.com/watch?v=aw2BxNGZvRQ"},
    {"id": "S6", "title": ("Madan Gowri, 'Real or Fake? Amazon Flipkart Great Online Sale': 15 lakh views, 2.4x the channel's usual "
                           "(counted 11 Nov 2026)"),
     "publisher": "YouTube", "date": "2026-11-11", "url": "https://www.youtube.com/watch?v=ekTKWgilPw4"},
    {"id": "S7", "title": ("Madurai Veeran Money Coach, 'JIO IPO, apply seyyalaama?': 2.6 lakh views, 2.6x the channel's usual "
                           "(counted 11 Nov 2026)"),
     "publisher": "YouTube", "date": "2026-11-11", "url": "https://www.youtube.com/watch?v=_m-p85J8Eu4"},
    {"id": "S8", "title": ("YouTube search 'gold jewellery wastage tamil': 22 Tamil long videos (median 14,526 views); this year 23 "
                           "(median 30,038; 3 over 1 lakh)"),
     "publisher": "youtube_supply.py", "date": "2026-11-14",
     "url": "https://www.youtube.com/results?search_query=gold+jewellery+wastage+tamil"},
    {"id": "S9", "title": "IPL 2027 mini-auction date and venue: Goa, 16 Dec 2026 (citing Cricinfo)", "publisher": "Outlook India",
     "date": "2026-10-26",
     "url": "https://www.outlookindia.com/sports/cricket/ipl-2027-mini-auction-date-venue-announced-goa-retention-deadline-report"},
    {"id": "S10", "title": "Google Trends daily trending searches, Tamil Nadu", "publisher": "Google Trends RSS", "date": "2026-11-14",
     "url": "https://trends.google.com/trending/rss?geo=IN-TN"},
    {"id": "S11", "title": "Hallmarking rules for gold jewellery (primary source for the parts of a jewellery bill), to read during research",
     "publisher": "Bureau of Indian Standards", "date": "2026-11-14", "url": "https://www.bis.gov.in"},
    {"id": "S12", "title": ("Company filings: quarterly results of listed companies (Bharti Airtel's revenue per user, Sun TV Network), "
                            "to read during research"),
     "publisher": "BSE India", "date": "2026-11-14", "url": "https://www.bseindia.com"},
    {"id": "S13", "title": ("Scheduled pegs, 14 Nov 2026 to 14 Feb 2027: Black Friday on 27 Nov 2026 by calendar maths; Indian e-commerce "
                            "joining is estimated"),
     "publisher": "NukeIt topic finder research (report 03)", "date": "2026-11-14", "file": "topic_finder research, 03_trend_timing.md"},
    {"id": "S14", "title": "GST rates on gold and on making charges (primary source), to read during research", "publisher": "CBIC GST portal",
     "date": "2026-11-14", "url": "https://cbic-gst.gov.in"},
    {"id": "S15", "title": "Offer documents filed for public issues (a draft prospectus is the primary source for any IPO numbers)",
     "publisher": "SEBI", "date": "2026-11-14", "url": "https://www.sebi.gov.in"},
]

T1 = {
    "id": "T1", "title": "Gold Fell \u20b95,000. So Why Didn't Your Jewellery Bill Fall? | In Tamil",
    "angle": "When gold falls, the jewellery bill barely moves: wastage, making charge and GST on top keep the shop's cut safe.",
    "route": "R1", "wallet_stake": True, "pillar": "P3", "vein": "money_systems", "format": "long",
    "timing": {"kind": "NOW", "peg": "Gold fell by more than \u20b95,000 in 5 days (12 to 14 Nov 2026)", "peg_date": "2026-11-12",
               "publish_by": "2026-11-28", "peg_type": "business", "status": "past_peak", "days_since_peak": 3,
               "share_of_peak_today": 0.6, "day2_share": 0.62, "rise_days": 2, "peak_over_baseline": 3.0, "trends_traffic": 5000,
               "measured": False, "signal": "example values (not measured)", "source_ids": ["S1", "S10"]},
    "drivers": D((3, "Everyone asks: gold fell, so why did my bill not fall?"),
                 (3, "Almost every Tamil family buys gold for weddings"),
                 (3, "Wastage and making charges are money people pay without seeing it"),
                 (3, "Jeweller, refiner, hallmark centre, GST, gold loan banks and you"),
                 (3, "Gold in wedding season is a mass passion"),
                 (2, "The flip: a price fall does not mean a cheaper bill"),
                 (2, "Fairness anger: who keeps the difference?"),
                 (2, "A one-line fact people can forward"),
                 (0, "No pride angle"),
                 (1, "Shops and families, no single hero"),
                 (2, "One clear action: read the bill line by line"),
                 (2, "Gold stays in the news through the wedding season")),
    "flags": F(news_peg=1),
    "fit": {"five_questions": Q(["Gold: every Tamil family buys it", "Jeweller, refiner, GST, hallmark centre, gold loan bank",
                                  "\u20b95,000 fall, bill barely moved", "Bill parts are set by BIS and GST rules",
                                  "Not 'buy now or not': who keeps the wastage"]),
            "foreign_or_unknown": False, "pure_tech": False,
            "repeat_of": "our Gold long video (made 4 days after a price news, it missed)",
            "new_angle_on_repeat": "the bill system, not the price news",
            "why": "A money system behind something Tamils buy for every wedding"},
    "safety": dict(SAFE, why="No forecast: we explain the bill, never where the price goes next"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S11", "S14"],
             "why": "Bill parts come from BIS hallmark rules and GST rates"},
    "saturation": {"verdict": "HOT", "method": "youtube_supply", "angle_fresh": True, "angle_clearly_new": False,
                   "numbers": {"relevance": {"n_tamil": 22, "median_views_tamil": 14526, "max_views_tamil": 447771, "n_tamil_100k": 3},
                               "this_year": {"n_tamil": 23, "median_views_tamil": 30038, "max_views_tamil": 2440693, "n_tamil_100k": 3}},
                   "angle_overlap_max": 0.36,
                   "why": "Fresh Tamil gold videos still pull 1 lakh plus; they ask how much the shop earns, we ask why your bill did not fall [S8]",
                   "source_ids": ["S8"]},
    "demand": {"level": 3, "evidence": [
        {"kind": "audience_theme", "text": "Gold and the jewellery bill is the top theme: 205 comments with 2,272 likes across 9 of 10 channel groups",
         "source_ids": ["S2"]},
        {"kind": "fresh_comments", "text": "On Biznez, about 12 viewer questions on wastage %, hallmark charge and GST on wastage",
         "source_ids": ["S2"]},
        {"kind": "news_volume", "text": "100 Tamil news items on gold in the last 7 days", "source_ids": ["S1"]}],
        "outlier": {"multiple": 11.5, "title": BIZNEZ_TITLE, "channel": "Biznez Stories", "date": "2026-10-21", "source_ids": ["S3"]},
        "why": "Viewers ask about the bill itself, and a jewellery-profit video made 11.5x its channel's usual"},
    "value": {"viewer_gets": "Next time they buy gold, they can read the bill and ask for the wastage in rupees",
              "values": ["V1", "V2", "V3", "V11"],
              "curiosity_point": "Gold fell \u20b95,000. Then why is your bill almost the same?",
              "why_it_works": ["Gold is the top thing Tamil viewers ask us to explain [S2]",
                               "A shop-profit video on gold made 11.5x its channel's usual [S3]",
                               "Wedding season keeps gold in the news"],
              "who_profits": "The jeweller's wastage and making charge, plus GST on both, sit on top of the gold price",
              "careful": "We never say where gold goes next, and we check wastage numbers against real bills."},
    "scope": {"sit": sit(3, 3, 3, 2, 1, 3, 3),
              "script_scope": "Story of one bill, line by line; 8 or more checkable numbers; our flip is the bill, not the price; 5 turns."},
    "source_ids": ["S1", "S2", "S3", "S8", "S11", "S14"]}

T2 = {
    "id": "T2", "title": "The Truth About Your Recharge Price Nobody Explains | In Tamil",
    "angle": "Cheap data was not a gift. It was step one of a plan: free first, pay later.",
    "route": "R2", "wallet_stake": True, "pillar": "P1", "vein": "other", "format": "long",
    "timing": {"kind": "TIMELESS", "daily_trigger": "Every family recharges every month, and every tariff story brings it back"},
    "drivers": D((3, "Why does my recharge keep going up after it was almost free?"),
                 (3, "Every phone user pays it every month"),
                 (2, "A known monthly cost that keeps rising"),
                 (3, "Telecom companies, investors, the regulator and you"),
                 (2, "A daily object, not a passion"),
                 (2, "The flip: free was the first step of the price rise"),
                 (2, "Mild anger at being trained to pay"),
                 (2, "A retellable line: free first, pay later"),
                 (0, "No pride angle"),
                 (2, "Rival companies and a price war"),
                 (1, "Mostly understanding, a little action"),
                 (2, "Stays true as long as tariffs rise")),
    "flags": F(),
    "fit": {"five_questions": Q(["Every Tamil phone user recharges", "Operators, investors, regulator, users",
                                  "The monthly bill rose after the free years", "Company filings give the revenue per user",
                                  "A system story, not 'best plan to buy'"]),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None,
            "why": "A business model behind a bill every family pays"},
    "safety": dict(SAFE, why="No company is accused; we explain a pricing pattern with filed numbers"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S12"],
             "why": "Revenue per user is in the companies' quarterly filings"},
    "saturation": {"verdict": "CROWDED", "method": "web_search_rough", "angle_fresh": True, "angle_clearly_new": False,
                   "why": "Many Tamil videos list recharge plans; few explain the free-first, pay-later system (rough, from web search)",
                   "source_ids": ["S4"]},
    "demand": {"level": 3, "evidence": [
        {"kind": "audience_theme", "text": "'Free first, pay later' is theme 6 of 25 in our listening study", "source_ids": ["S2"]},
        {"kind": "fresh_comments", "text": "A viewer comment on the Jio playbook got 177 likes", "source_ids": ["S2"]}],
        "outlier": {"multiple": 2.8, "title": "Airtel's new calls-only recharge plans", "channel": "ET Tamil", "date": "2026-10-21",
                    "source_ids": ["S4"]},
        "why": "Viewers bring up the playbook themselves, and recharge videos beat their channel's usual"},
    "value": {"viewer_gets": "They see the plan behind their monthly bill and spot it in the next app that starts free",
              "values": ["V1", "V2", "V5", "V7"],
              "curiosity_point": "Data was almost free 10 years ago. Who planned the price you pay today?",
              "why_it_works": ["Viewers already talk about this playbook in comments [S2]",
                               "A recharge video made 2.8x its channel's usual [S4]",
                               "Every viewer pays this bill every month"],
              "who_profits": "Telecom companies after the price war, and their investors",
              "careful": "We show filed numbers and never say any company cheated."},
    "scope": {"sit": sit(3, 2, 2, 3, 2, 3, 2),
              "script_scope": "Price war story with named rivals; revenue per user over 10 years; our flip; 4 to 5 turns."},
    "source_ids": ["S2", "S4", "S12"]}

T3 = {
    "id": "T3", "title": "Black Friday Is NOT a Sale. It's a Plan.",
    "angle": "The 'sale price' is set months before the sale day, and Indian apps now copy the same calendar.",
    "route": "R3", "wallet_stake": True, "pillar": "P2", "vein": "fmcg_food_retail", "format": "short",
    "timing": {"kind": "NOW", "peg": "Black Friday, 27 Nov 2026, and Indian app sales around it", "peg_date": "2026-11-27",
               "publish_by": "2026-11-25", "peg_type": "scheduled", "status": "scheduled_ahead", "measured": False,
               "signal": "calendar date", "source_ids": ["S13"]},
    "drivers": D((2, "Is the sale price real?"), (2, "Most young viewers shop on apps"), (2, "Their own cart money"),
                 (1, "One trick: the planned price"), (2, "Known sale season"), (2, "The flip: the sale is planned"),
                 (1, "Mild surprise"), (2, "Easy to forward"), (0, "No pride"), (0, "No people"),
                 (2, "Check the price history"), (3, "Sale season peaks on the date")),
    "flags": F(news_peg=1, fits_in_60_seconds=1),
    "fit": {"five_questions": Q(["App sales: young Tamils buy here", "Retailers, brands, apps, you", "A 'discount' that is not one",
                                  "Price history pages show it", "A world habit copied in India"]),
            "foreign_or_unknown": True, "pure_tech": False, "repeat_of": None,
            "why": "Buyer psychology on a sale our viewers shop in"},
    "safety": dict(SAFE, why="No brand is named as cheating"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S13"],
             "why": "The date is fixed; prices can be checked on the day"},
    "saturation": {"verdict": "CROWDED", "method": "web_search_rough", "angle_fresh": False, "angle_clearly_new": False,
                   "why": "Boss Wallah and Madan Gowri already did 'real or fake sale' and pulled big views [S5] [S6]",
                   "source_ids": ["S5", "S6"]},
    "demand": {"level": 2, "evidence": [
        {"kind": "audience_theme", "text": "Supermarket and sale psychology is theme 15 of 25", "source_ids": ["S2"]}],
        "outlier": {"multiple": 7.2, "title": "Amazon Flipkart Sale, Don't Buy Before Watching! 10 Shopping Mistakes",
                    "channel": "Boss Wallah (Tamil)", "date": "2026-10-11", "source_ids": ["S5"]},
        "why": "Sale videos beat their channel's usual"},
    "value": {"viewer_gets": "They check the price history before they tap buy", "values": ["V2", "V5", "V11"],
              "curiosity_point": "Why does the 'sale price' look the same every year?",
              "why_it_works": ["Sale videos made 7.2x their channel's usual [S5]", "The date is fixed, so we can plan the publish day"],
              "who_profits": "Apps and brands that move old stock at planned prices",
              "careful": "Our angle overlaps two big Tamil videos, so we need a new question first."},
    "scope": {"sit": sit(1, 1, 1, 1, 0, 2, 2), "script_scope": "One trick, one example; fits in 60 seconds."},
    "source_ids": ["S5", "S6", "S13"]}

T4 = {
    "id": "T4", "title": "Jio IPO: Should You Apply? | In Tamil",
    "angle": "Should our viewers apply for the Jio IPO?",
    "route": "R2", "wallet_stake": True, "pillar": "P3", "vein": "money_systems", "format": "long",
    "timing": {"kind": "NOW", "peg": "Reliance Jio IPO talk", "peg_date": "2026-11-09", "publish_by": "2026-11-28",
               "peg_type": "business", "status": "past_peak", "days_since_peak": 5, "share_of_peak_today": 0.3,
               "measured": False, "signal": "example values (not measured)", "source_ids": ["S7"]},
    "drivers": D((2, "Should I apply?"), (2, "Many young investors"), (3, "Their own money"), (2, "Company, bankers, investors"),
                 (2, "Jio is a daily brand"), (1, "No real flip"), (2, "Excitement"), (1, "Not very retellable"),
                 (1, "Indian company"), (1, "Faceless"), (3, "A money decision soon"), (1, "Fades after listing")),
    "flags": F(news_peg=1),
    "fit": {"five_questions": Q(["Jio is a daily brand", "Company, bankers, anchor investors, you", "IPO size",
                                  "The draft prospectus", "Not done on our channel"]),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None,
            "why": "A money story about a brand our viewers use"},
    "safety": dict(SAFE, stock_tips=True, why="'Should you apply?' is a stock tip, which 02 and our viewers punish"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S15"], "why": "The draft prospectus is filed with SEBI"},
    "saturation": {"verdict": "NOT CHECKED", "method": "not_checked", "angle_fresh": False, "angle_clearly_new": False,
                   "why": "not checked, because the safety gate already drops it", "source_ids": []},
    "demand": {"level": 2, "evidence": [
        {"kind": "audience_theme", "text": "First-time investing is theme 19 of 25", "source_ids": ["S2"]}],
        "outlier": {"multiple": 2.6, "title": "JIO IPO, apply seyyalaama?", "channel": "Madurai Veeran Money Coach",
                    "date": "2026-10-21", "source_ids": ["S7"]},
        "why": "IPO videos beat their channel's usual"},
    "value": {"viewer_gets": "A yes or no on applying", "values": ["V4", "V11"],
              "curiosity_point": "Should you apply for the Jio IPO?",
              "why_it_works": ["IPO videos beat their channel's usual [S7]"],
              "who_profits": "The company and its bankers",
              "careful": "This is a stock tip; we do not make these."},
    "scope": {"sit": sit(2, 2, 2, 1, 1, 3, 2), "script_scope": "Numbers from the prospectus; no story."},
    "source_ids": ["S7", "S15"]}

T5 = {
    "id": "T5", "title": "Who Really Profits From a Star Wedding? | In Tamil",
    "angle": "Use the wedding news to show the Sun group's money map.",
    "route": "R1", "wallet_stake": True, "pillar": "P1", "vein": "cinema_celebrity", "format": "long",
    "timing": {"kind": "NOW", "peg": "Anirudh and Kavya Maran wedding cost stories (News18 Tamil, 14 Nov 2026)", "peg_date": "2026-11-12",
               "publish_by": "2026-11-28", "peg_type": "person", "status": "past_peak", "days_since_peak": 2,
               "share_of_peak_today": 0.1, "measured": False, "signal": "example values (not measured)", "source_ids": ["S2"]},
    "drivers": D((2, "Who pays for a star wedding?"), (2, "Most adults watch Sun TV"), (0, "Not the viewer's money"),
                 (2, "Sun TV, SRH, Sun Pictures, music labels"), (3, "Cinema and cricket stars"), (1, "Mild surprise"),
                 (1, "Mild"), (2, "Gossip people forward"), (1, "Tamil stars"), (2, "Named people"), (0, "No action"),
                 (0, "A one-week celebrity spike")),
    "flags": F(news_peg=1),
    "fit": {"five_questions": Q(["Sun TV is in most homes", "Sun TV, SRH, Sun Pictures, labels", "Wedding cost headlines",
                                  "Sun TV Network files its results", "Sun TV through the wedding is a fresh hook"]),
            "foreign_or_unknown": False, "pure_tech": False, "repeat_of": None,
            "why": "A Tamil media business behind a celebrity story"},
    "safety": dict(SAFE, why="We stay with filed company numbers, never the couple's private spending"),
    "data": {"core_numbers_checkable": True, "primary_source_ids": ["S12"], "why": "Sun TV Network is a listed company"},
    "saturation": {"verdict": "CROWDED", "method": "web_search_rough", "angle_fresh": False, "angle_clearly_new": False,
                   "why": "Many Tamil channels already covered the wedding cost (rough, from web search)", "source_ids": ["S2"]},
    "demand": {"level": 1, "evidence": [
        {"kind": "fresh_comments", "text": "'SRH Kalaignar family' got 72 likes on our Painting Short", "source_ids": ["S2"]}],
        "outlier": None, "why": "Some interest in the family's businesses"},
    "value": {"viewer_gets": "A map of who owns what in Tamil TV and cricket", "values": ["V2", "V5", "V9"],
              "curiosity_point": "Who earns when a star gets married?",
              "why_it_works": ["Viewers already ask about the family's businesses [S2]"],
              "who_profits": "The Sun group's TV, film and cricket businesses",
              "careful": "Celebrity spikes fade in days; never guess private spending."},
    "scope": {"sit": sit(2, 2, 1, 2, 3, 2, 1),
              "script_scope": "A family business map; enough for 10 minutes only with a bigger system."},
    "source_ids": ["S2", "S12"]}

doc = {"schema": "nukeit-topic-finder/candidates v1", "run_date": "2026-11-14", "job": "A", "mode": "CODE_LIVE", "lead_days": 14,
       "example": True,
       "routes_checked": {"R1": {"ideas": 6, "note": ""}, "R2": {"ideas": 7, "note": ""}, "R3": {"ideas": 4, "note": ""}},
       "listening": {"youtube_comments": "from the 14 Nov 2026 listening study (39 videos)", "reddit": "from the same study (12 feeds)",
                     "instagram": "skipped (Apify is paid; not asked in this example)",
                     "trends_news": "Google Trends and Google News, 14 Nov 2026"},
       "next_peg": {"date": "2026-12-16", "name": "IPL 2027 mini-auction, Goa", "source_ids": ["S9"]},
       "sources": sources, "candidates": [T1, T2, T3, T4, T5]}

if __name__ == "__main__":
    with open(SK + "/assets/candidates_example.json", "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    print("wrote example with", len(doc["candidates"]), "candidates")
