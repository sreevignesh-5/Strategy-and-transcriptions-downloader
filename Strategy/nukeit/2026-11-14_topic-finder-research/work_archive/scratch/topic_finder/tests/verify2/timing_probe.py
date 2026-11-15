"""Probe tf_model.timing_call and saturation_verdict for the fix-2 claims. usage: python timing_probe.py <skill scripts dir>"""
import sys
sys.path.insert(0, sys.argv[1])
import tf_model as tm

w = tm.load_weights()
base = {"kind": "NOW", "peg_type": "business", "publish_by": "2026-11-28", "measured": True}


def show(name, t, run="2026-11-14"):
    r = tm.timing_call(dict(base, **t), run, w)
    print(f"{name}: decision={r['decision']} p={r.get('p_still') if 'p_still' in r else r.get('p')} "
          f"too_small={r.get('too_small')} before_peg={r.get('curve_before_peg')}")
    print("   plain:", r["plain"])
    print("   label:", r.get("label"))


# 1. big curve, past peak, peak 5 days before the peg -> HOOK ONLY, check again in 2 days
show("big past_peak before peg", {"status": "past_peak", "days_since_peak": 5, "share_of_peak_today": 0.4, "day2_share": 0.5,
                                  "peak_over_baseline": 12, "wiki_peak_views": 40000, "peg_date": "2026-11-14"})
# 2. big curve, past peak, peak on the peg day -> normal table read
show("big past_peak at peg", {"status": "past_peak", "days_since_peak": 2, "share_of_peak_today": 0.5, "day2_share": 0.5,
                              "peak_over_baseline": 12, "wiki_peak_views": 40000, "peg_date": "2026-11-12"})
# 3. Tata-like
show("tata-like", {"status": "past_peak", "days_since_peak": 15, "share_of_peak_today": 0.51, "day2_share": None,
                   "peak_over_baseline": 1.88, "wiki_peak_views": 1275, "peg_date": "2026-11-14"})
# 4. big but near normal (pob 2.5, floor ok)
show("big near-normal", {"status": "rising", "rise_days": 2, "peak_over_baseline": 2.5, "wiki_peak_views": 20000,
                         "peg_date": "2026-11-13"})
# 5. scheduled ahead (hard date) with a small curve -> must not be overridden
show("scheduled small", {"status": "scheduled_ahead", "peak_over_baseline": 1.2, "wiki_peak_views": 800,
                         "peg_date": "2026-11-30", "publish_by": "2026-11-28"})
# 6. scheduled past, non-film (hard rule SKIP NEWS ANGLE) with small curve
show("scheduled past small", {"status": "scheduled_ahead", "peak_over_baseline": 1.2, "wiki_peak_views": 800,
                              "peg_date": "2026-11-19"})
# 7. no wiki, no trends numbers at all, rising, measured
show("no numbers", {"status": "rising", "rise_days": 2, "peg_date": "2026-11-13"})
# 8. pob missing but floor ok
show("pob missing", {"status": "rising", "rise_days": 2, "wiki_peak_views": 20000, "peg_date": "2026-11-13"})

# saturation: relevance 3, this_year 5
rel = {"n_tamil": 3, "n_tamil_100k": 0, "best": 27162, "median": 8100}
yr = {"n_tamil": 5, "n_tamil_100k": 2, "best": 226615, "median": 27000}
try:
    print("sat rel3/yr5:", tm.saturation_verdict(rel, yr, w))
    print("sat rel3/yr3:", tm.saturation_verdict(rel, dict(yr, n_tamil=3, n_tamil_100k=0), w))
except Exception as e:
    print("sat error", type(e).__name__, e)
