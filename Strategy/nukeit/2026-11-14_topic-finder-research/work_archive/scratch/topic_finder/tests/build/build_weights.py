"""One-off: build the skill's model/weights.json from model/weights_v1.json (v1.2) plus the timing tables
the skill needs (03 trend study CSVs) and the saturation DEAD rule. Run once by the step-2 builder."""
import csv, json, hashlib
W = "<work folder>"
SK = "<repo>/.claude/skills/nukeit-topic-finder"
src = W + "/model/weights_v1.json"
w = json.load(open(src, encoding="utf-8"))
T = W + "/research/trend_study/"

def rows(name):
    return list(csv.DictReader(open(T + name, encoding="utf-8")))

def num(v):
    try:
        f = float(v)
        return int(f) if f.is_integer() and "." not in v else f
    except Exception:
        return v

d2 = [{k: num(v) for k, v in r.items()} for r in rows("early_signal_d2.csv")]
r3 = [{k: num(v) for k, v in r.items()} for r in rows("early_signal_r3.csv")]
pre = [{k: num(v) for k, v in r.items()} for r in rows("prepeak_by_type.csv")]
tim = w["timing"]
tim["early_signal_d2"] = d2
tim["early_signal_d2_note"] = ("E: 03 section B; day +2 views as a share of the peak vs the share still at 10% of peak or more at +14 "
                               "days after the peak (n 250). Time split Apr to Jul vs Aug to Oct: AUC 0.84, Brier 0.168 (the clean "
                               "out-of-time result). Used as a cross-check in the Details box.")
tim["early_signal_r3"] = r3
tim["prepeak_by_type"] = pre
tim["prepeak_note"] = ("E: 03 section B prepeak_by_type.csv: share of the extra attention (day -7 to +14) before and after the "
                       "peak day. SCHED 0.327 before: about 1 in 3 for dated events, so publish 0 to 3 days before the date.")
tim["skill_use"] = ("I (step-2 build, 14 Nov 2026): the chance used for the decision is lookup_spot_day at the publish horizon "
                    "(p7 if publish is 7 days away or less, else p14), with k rounded down to the table's k (0,1,2,3,5,7); "
                    "rising topics use rising_by_type; scheduled or yearly dates already past give SKIP NEWS ANGLE; dates still "
                    "ahead give GO NEWS with publish 0 to 3 days before. Thresholds from 'decision'. A trend under the floor "
                    "cannot be GO NEWS (at most HOOK ONLY). The points rule and the day-2 table are shown as cross-checks only "
                    "(03 says the points rule was tuned on all the data).")
tim["type_map_prepeak"] = {"business": "BIZ", "film": "FILM", "other": "OTHER", "person": "PERSON", "policy": "POLICY",
                           "yearly": "RECUR", "scheduled": "SCHED", "sudden": "SUDDEN"}
tim["floor"] = {"trends_traffic_min": 2000, "wiki_peak_min": 5000,
                "note": "E: 03 section C step 5 (our sample's floor was a Wikipedia India peak of 5,000 a day); I: Trends 2000+"}
sat = w["saturation"]
sat["dead_rule"] = {"relevance_n_tamil_min": 4, "this_year_n_tamil_max": 2, "relevance_median_below": 10000,
                    "relevance_max_below": 50000,
                    "note": "I (step-2 build, first guess, not fitted): 02 says DEAD = few fresh videos and old ones also weak; "
                            "coded as: not an OPEN GAP, 2 or fewer Tamil videos this year, and the older Tamil videos have a "
                            "median under 10,000 and a best under 50,000 views. Calibrate on known hits and misses."}
sat["order_coded"] = ["OPEN GAP", "SATURATED", "HOT", "DEAD", "CROWDED"]
sat["long_form_min_seconds"] = 180
sat["this_year_filter"] = "sp=EgIIBQ%253D%253D (YouTube search 'this year' filter, 02 section 3.2)"
w["skill_copy"] = {"copied_from": "topic_finder/model/weights_v1.json (v1.2, train.py, 14 Nov 2026)",
                   "copied_on": "2026-11-14",
                   "sha256_of_source": hashlib.sha256(open(src, "rb").read()).hexdigest(),
                   "added": ["timing.early_signal_d2", "timing.early_signal_r3", "timing.prepeak_by_type",
                             "timing.skill_use", "timing.type_map_prepeak", "timing.floor", "saturation.dead_rule",
                             "saturation.order_coded", "saturation.long_form_min_seconds", "saturation.this_year_filter"],
                   "unchanged": "every model number (long, challenger, confidence_rule, shorts, selfcheck, retrain, ...)"}
w["provenance"]["skill_copy"] = "E: build step 2 (14 Nov 2026); the added timing tables are E from research/trend_study/*.csv; the DEAD rule is I"
w["provenance"]["timing"] = w["provenance"]["timing"] + "; plus early_signal_d2, early_signal_r3 and prepeak_by_type (E, same study)"
w["provenance"]["saturation"] = w["provenance"]["saturation"] + "; DEAD rule numbers are I (step 2, first guess)"
json.dump(w, open(SK + "/model/weights.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", SK + "/model/weights.json", "blocks", len(w))
