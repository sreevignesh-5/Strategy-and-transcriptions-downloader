"""Self-test for nukeit-topic-finder. Offline: no network calls. Run it after any change to the scripts or weights.

  python selftest.py            prints PASS or FAIL for each check and exits 1 if any check fails

What it checks:
  model       weights match train.py (selfcheck rows), the 05 anchors as revised in v1.2 (IPL and Pepsi above NEET,
              RTE and Jana Nayagan with gates applied; Who Runs India recorded as a known miss), NEET fails G2,
              bad calls refused, unknown keys warned, why lines, low-ceiling path gives Low
  gates       a policy topic with no money system fails G2; with a money system it passes; forecasts and stock tips fail
  timing      a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE (14-day lead); rising films, scheduled dates,
              the size floor; a film released before publish day is not SKIP; news-count curves are held at HOOK
              ONLY; the floor and day-15 lines; no day-2 cross-check after day 3
  steps       saturation verdicts from numbers, demand levels, value and scope routing, score bands
  verdict     GO / MAYBE / dropped rules, the order (GO, MAYBE, then P, demand, model), the page limits, the
              route-mix swap and the routes line (a Tamil Nadu GO cut by the limit is not "nothing today")
  fixes       review round 1: signals merge (A7 keeps A3), run date (TF_RUN_DATE), a refused connection stops a
              host, Instagram capped plan, Tamil supply filters, snapshot date, Chat log import, scorer offsets
  round 2     review round 2: small or near-normal curves quote no table, a curve that peaked before the news is
              held, hard date rules stay, OPEN GAP needs both searches, model source paths and table test results,
              Step 7 bands marked rough without calibration, card-face jargon, the 'Shorts: none today' line, no
              local paths in scored.json, offsets in the log and in retrain, the outlier cache
  round 3     review round 3: a GO needs a primary source we have read (a bare homepage, a 'to read during research'
              note or read false makes it MAYBE), the curve's peak date for the before-the-news guard, the 'news hook'
              label for too-small curves, plain gate reasons on the page, the timing source's wording, and the
              real-viewer comment filter (no uploader, copies, links, phone numbers or promotion)
  round 4     after the first claude.ai test, its review and the confirmation: value.stage is required; on a deal
              stage short of closed, finished-deal words ("now owns", "acquires", "buys", Tanglish too) are refused;
              "closed" needs Careful to cite a listed source; "not a deal" is never blocked (a check line instead);
              inline [S#] ids must exist; malformed files never crash; the bundled Opus 5.5 scorer offsets load and
              match the repo copy; source labels ('Note:' for notes, links for www); one version everywhere
  round 5     fewer tool calls in Claude chat: brief.py packs the references into at most 5 parts, and
              score_topics.py --page scores and builds the page in one command
  round 6     official APIs (offline, with fake answers): Reddit posts and comments, our own Instagram comments,
              the real-viewer filter, stop at HTTP 429, "skipped" without keys, tokens never in results or caches
  checks      candidates.json errors are caught (missing driver, inflated demand, missing cite, certainty words,
              saturation verdict that does not match its numbers)
  end to end  the bundled example scores and renders offline: 1 GO, 2 MAYBE, 2 dropped, all 3 routes, one Short;
              the page has no em or en dashes, no emojis, sources only at the end, at most 3 cards; reruns do not
              double the prediction log; "No topic for today" when nothing passes
  retrain     the recipe checks (zero change reproduces every table), the fewer-than-12 path on the SAMPLE Studio
              file, and the full fit path on 13 synthetic rows
  code        Python 3.11 syntax (ast feature_version and the 3.12 f-string token check), standard library imports
              only, no secrets or email addresses in the skill
Python 3.11, standard library only.
"""
import ast
import copy
import io
import json
import os
import re
import shutil
import sys
import tempfile
import tokenize
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

SKILL = tc.skill_dir()
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))


def quiet(fn, *a, **k):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn(*a, **k)
    return rc, buf.getvalue()


def example():
    return json.loads((SKILL / "assets" / "candidates_example.json").read_text(encoding="utf-8"))


def base_candidate():
    """A clean passing long candidate to vary in the tests (taken from the bundled example, T1)."""
    doc = example()
    return doc, copy.deepcopy(doc["candidates"][0])


# ------------------------------------------------------------------ model
def test_model(w):
    ok, worst, notes = tm.self_check(w)
    check("model: weights match train.py, anchors (IPL and Pepsi above NEET, RTE, Jana Nayagan), NEET fails G2, input checks",
          ok, f"largest difference {worst:.1e}; " + "; ".join(notes))
    A = w["anchor_tests"]
    check("model: Who Runs India recorded as a known miss (not tested as an anchor)", "Who Runs India" in A.get("known_miss", ""))
    ex = tm.predict(tm.EXAMPLE, w)
    check("model: the views model never says Medium or High on its own in v1.2", ex["confidence"] == "Low")


# ------------------------------------------------------------------ gates
def test_gates():
    doc, c = base_candidate()
    pol = copy.deepcopy(c)
    pol["flags"]["policy_or_politics_debate"] = 1
    pol["drivers"]["D4"]["score"] = 1
    st, fmt, _ = tm.gate_step(pol, "long")
    check("gates: a policy topic with no money system (D4 1) fails G2", st["gates"]["G2_safety"] == "fail", st["reason"])
    t = tm.evaluate_topic(pol, doc["run_date"], W)
    check("gates: that policy topic is dropped at Step 2", t["verdict"] == "DROP" and t["decided_at_step"] == 2, t["reason"])
    pol2 = copy.deepcopy(c)
    pol2["flags"]["policy_or_politics_debate"] = 1
    st2, _, _ = tm.gate_step(pol2, "long")
    check("gates: a policy topic with a money system (D4 3) passes G2", st2["gates"]["G2_safety"] == "pass")
    fc = copy.deepcopy(c)
    fc["flags"]["forecast"] = 1
    check("gates: a forecast fails G2", tm.gate_step(fc, "long")[0]["gates"]["G2_safety"] == "fail")
    tip = copy.deepcopy(c)
    tip["safety"]["stock_tips"] = True
    check("gates: stock tips fail G2", tm.gate_step(tip, "long")[0]["gates"]["G2_safety"] == "fail")
    small = copy.deepcopy(c)
    small["drivers"]["D4"]["score"] = 1
    st3, fmt3, routed = tm.gate_step(small, "long")
    check("gates: G4 routes D4 1 to a Short, and a Short needs only D4 1 for G1",
          fmt3 == "short" and routed and st3["gates"]["G1_fit"] == "pass")
    nostake = copy.deepcopy(c)
    nostake["route"], nostake["wallet_stake"] = "R3", False
    check("gates: a world story with no wallet stake fails G1", tm.gate_step(nostake, "long")[0]["gates"]["G1_fit"] == "fail")
    check("gates: R3 with a wallet stake is R2 for the model (rubric route)",
          tm.model_route(dict(c, route="R3", wallet_stake=True)) == "R2")


# ------------------------------------------------------------------ timing
def test_timing():
    base = {"kind": "NOW", "peg": "x", "peg_date": "2026-11-12", "publish_by": "2026-11-28", "peg_type": "person",
            "status": "past_peak", "days_since_peak": 2, "share_of_peak_today": 0.10, "measured": True, "source_ids": ["S1"],
            "trends_traffic": 5000}
    r = tm.timing_call(base, "2026-11-14", W)
    check("timing: a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE (05 anchor, 14-day lead)",
          r["decision"] == "SKIP NEWS ANGLE", f"p {r['p_publish']}")
    r2 = tm.timing_call(dict(base, peg_type="business", share_of_peak_today=0.10), "2026-11-14", W)
    check("timing: the same at 10% for a business trend is also SKIP NEWS ANGLE", r2["decision"] == "SKIP NEWS ANGLE")
    r3 = tm.timing_call(dict(base, status="rising", peg_type="film"), "2026-11-14", W)
    check("timing: a rising film trend gets GO NEWS (85 in 100 still wanted)", r3["decision"] == "GO NEWS", f"p {r3['p_publish']}")
    r4 = tm.timing_call(dict(base, status="rising", peg_type="film", trends_traffic=None), "2026-11-14", W)
    check("timing: with the trend's size not measured, GO NEWS drops to HOOK ONLY", r4["decision"] == "HOOK ONLY")
    r5 = tm.timing_call(dict(base, status="scheduled_ahead", peg_type="scheduled", peg_date="2026-11-30"), "2026-11-14", W)
    check("timing: a dated event still ahead gets GO NEWS (publish 0 to 3 days before)", r5["decision"] == "GO NEWS")
    r6 = tm.timing_call(dict(base, status="scheduled_ahead", peg_type="scheduled", peg_date="2026-11-20"), "2026-11-14", W)
    check("timing: a dated event that falls before our publish date gets SKIP NEWS ANGLE", r6["decision"] == "SKIP NEWS ANGLE")
    r7 = tm.timing_call(dict(base, days_since_peak=3, share_of_peak_today=0.6, peg_type="business"), "2026-11-14", W)
    check("timing: 60% of the peak on day 3 gets GO NEWS", r7["decision"] == "GO NEWS", f"p {r7['p_publish']}")
    check("timing: the plain line uses a natural frequency", "in 10" in r7["plain"] or "in 20" in r7["plain"], r7["plain"])
    film = dict(base, status="scheduled_ahead", peg_type="film", peg_date="2026-11-19", wiki_peak_views=74974)
    r8 = tm.timing_call(film, "2026-11-14", W)
    check("timing: a film released 9 days before publish day is read with the film table, not SKIP",
          r8["decision"] == "GO NEWS" and r8["p_publish"] > 0.8, f"{r8['decision']} {r8['p_publish']}")
    r9 = tm.timing_call(dict(film, peg_type="scheduled"), "2026-11-14", W)
    r9b = tm.timing_call(dict(film, peg_type="yearly"), "2026-11-14", W)
    check("timing: a past match, result or yearly day is still SKIP NEWS ANGLE",
          r9["decision"] == "SKIP NEWS ANGLE" and r9b["decision"] == "SKIP NEWS ANGLE")
    rough_skip = tm.timing_call(dict(base, measured=False), "2026-11-14", W)
    rough_go = tm.timing_call(dict(base, status="rising", peg_type="film", measured=False), "2026-11-14", W)
    check("timing: a curve from news counts (measured false) is held at HOOK ONLY both ways, and labelled rough",
          rough_skip["decision"] == "HOOK ONLY" and rough_go["decision"] == "HOOK ONLY" and rough_skip["rough"]
          and "Rough" in rough_skip["plain"] and "JUDGMENT" in rough_skip["label"], rough_skip["plain"])
    tata = dict(base, peg_type="business", days_since_peak=15, share_of_peak_today=0.51, day2_share=0.54,
                trends_traffic=None, wiki_peak_views=1275, peak_over_baseline=1.88)
    r10 = tm.timing_call(tata, "2026-11-14", W)
    check("timing (round 2): a near-normal curve (1.88x, peak 1,275 a day) quotes no table: HOOK ONLY, 'the news is small', told as timeless",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly. The news is small") and "2x usual" in r10["plain"]
          and " in 10" not in r10["plain"] and r10["p_publish"] is None and "timeless" in r10["plain"]
          and any("too small" in n for n in r10["notes"]) and r10["label"].startswith("JUDGMENT"), r10["plain"])
    check("timing: day 15 after the peak is flagged in Details only (not on the card), a curve that peaked before the news "
          "is flagged, and no day-2 or points cross-check after day 3",
          "outside our tables" not in r10["plain"] and any("outside our tables" in n for n in r10["notes"])
          and any("before the news" in n for n in r10["notes"]) and not r10["cross_checks"], r10["plain"])
    a2b = dict(base, status="rising", peg_type="business", trends_traffic=None, wiki_peak_views=2266, peak_over_baseline=26.98)
    r12 = tm.timing_call(a2b, "2026-11-14", W)
    check("timing (round 2): under the size floor (2,266 a day) no table chance is quoted; the line names 5,000",
          r12["decision"] == "HOOK ONLY" and "2,266" in r12["plain"] and "5,000" in r12["plain"] and " in 10" not in r12["plain"]
          and r12["p_publish"] is None, r12["plain"])
    big = dict(base, peg_type="business", days_since_peak=10, share_of_peak_today=0.6, peg_date="2026-11-14",
               trends_traffic=None, wiki_peak_views=50000, peak_over_baseline=20.0)
    r13 = tm.timing_call(big, "2026-11-14", W)
    check("timing (round 2): a big curve whose peak is 10 days before the news is held at HOOK ONLY (it cannot show the news)",
          r13["decision"] == "HOOK ONLY" and "ends before this news" in r13["plain"] and r13["p_publish"] is None, r13["plain"])
    yearly_small = tm.timing_call(dict(film, peg_type="yearly", wiki_peak_views=900, peak_over_baseline=1.5), "2026-11-14", W)
    check("timing (round 2): the size rule never overrides a hard date rule (a past yearly day stays SKIP NEWS ANGLE)",
          yearly_small["decision"] == "SKIP NEWS ANGLE", yearly_small["plain"])
    r11 = tm.timing_call(dict(base, peg_type="business", days_since_peak=3, share_of_peak_today=0.4), "2026-11-14", W)
    check("timing: past the peak, the card gives both a tenth and a quarter of the peak",
          "a tenth of their peak interest" in r11["plain"] and "a quarter" in r11["plain"], r11["plain"])


# ------------------------------------------------------------------ steps
def test_steps():
    S = W["saturation"]
    def blk(n, med, mx, k):
        return {"n_tamil": n, "median_views_tamil": med, "max_views_tamil": mx, "n_tamil_100k": k}
    check("saturation: 3 Tamil videos is an OPEN GAP", tm.saturation_verdict(blk(3, 5000, 9000, 0), blk(1, 0, 0, 0), W) == "OPEN GAP")
    check("saturation (round 2): 3 in the main search but 5 this year with 2 over 1 lakh is HOT, not OPEN GAP",
          tm.saturation_verdict(blk(3, 8051, 27162, 0), blk(5, 27162, 226615, 2), W) == "HOT")
    check("saturation: 8 fresh videos with median under 20,000 is SATURATED",
          tm.saturation_verdict(blk(20, 9000, 90000, 0), blk(8, 15000, 60000, 0), W) == "SATURATED")
    check("saturation: 2 fresh videos over 1 lakh is HOT",
          tm.saturation_verdict(blk(20, 9000, 300000, 2), blk(5, 40000, 300000, 2), W) == "HOT")
    check("saturation: few fresh videos and weak old ones is DEAD",
          tm.saturation_verdict(blk(6, 3000, 20000, 0), blk(1, 2000, 2000, 0), W) == "DEAD")
    check("saturation: otherwise CROWDED", tm.saturation_verdict(blk(12, 30000, 200000, 1), blk(5, 25000, 150000, 1), W) == "CROWDED")
    check("saturation: the coded order is OPEN GAP, SATURATED, HOT, DEAD, CROWDED",
          S.get("order_coded") == ["OPEN GAP", "SATURATED", "HOT", "DEAD", "CROWDED"])
    ev = lambda k: {"kind": k, "text": "x", "source_ids": ["S1"]}  # noqa: E731
    out = {"multiple": 3.1, "title": "t", "channel": "c", "date": "2026-10-01", "source_ids": ["S1"]}
    lv = lambda e, o: tm.demand_level({"evidence": e, "outlier": o}, "2026-11-14")[0]  # noqa: E731
    check("demand: nothing is level 0", lv([], None) == 0)
    check("demand: news volume alone does not count", lv([ev("news_volume")], None) == 0)
    check("demand: one ask kind is level 1", lv([ev("reddit")], None) == 1)
    check("demand: two ask kinds is level 2", lv([ev("reddit"), ev("audience_theme")], None) == 2)
    check("demand: outlier plus one ask kind is level 2", lv([ev("trends")], out) == 2)
    check("demand: outlier plus two ask kinds is level 3", lv([ev("trends"), ev("fresh_comments")], out) == 3)
    check("demand: an outlier older than 12 months does not count", lv([], dict(out, date="2025-09-01")) == 0)
    check("demand: an evidence item without a source does not count", lv([{"kind": "reddit", "text": "x", "source_ids": []}], None) == 0)
    doc, c = base_candidate()
    thin = copy.deepcopy(c)
    thin["value"]["values"] = ["V3", "V4", "V5"]
    st, fmt, routed = tm.value_scope_step(thin, "long")
    check("value: a long idea without V1 or V2 is weak", st["status"] == "weak" and fmt == "long")
    short = copy.deepcopy(c)
    short["scope"]["sit"] = {k: 1 for k in tm.SIT_KEYS}
    st2, fmt2, routed2 = tm.value_scope_step(short, "long")
    check("scope: sit test under 14 turns a long idea into a Short", fmt2 == "short" and routed2)
    check("score: 55 passes, 54.9 is weak, 39.9 drops",
          [tm.score_step(55)["status"], tm.score_step(54.9)["status"], tm.score_step(39.9)["status"]] == ["pass", "weak", "fail"])
    check("rules: the numbers in RULES match the lead's decision (55, 40, demand 1, sit 14, 3 cards, 4 Shorts, 60% and 20%)",
          (tm.RULES["p_go"], tm.RULES["p_floor"], tm.RULES["demand_go"], tm.RULES["sit_long_min"], tm.RULES["max_long_cards"],
           tm.RULES["max_short_lines"], tm.RULES["timing_go_news"], tm.RULES["timing_hook_only"]) == (55.0, 40.0, 1, 14, 3, 4, 0.6, 0.2))


# ------------------------------------------------------------------ verdict and order
def test_verdict():
    P = lambda n, s: {"step": n, "status": s, "reason": f"r{n}", "short": f"s{n}"}  # noqa: E731
    allp = [P(i, "pass") for i in range(1, 8)]
    check("verdict: all steps pass is GO", tm.verdict_from_steps(allp)[0] == "GO")
    one = [P(i, "weak" if i == 4 else "pass") for i in range(1, 8)]
    check("verdict: one weak step is MAYBE", tm.verdict_from_steps(one)[:2] == ("MAYBE", 4))
    two = [P(i, "weak" if i in (3, 5) else "pass") for i in range(1, 8)]
    v2 = tm.verdict_from_steps(two)
    check("verdict: two weak steps drop at the second one", v2[0] == "DROP" and v2[1] == 5)
    fl = [P(i, "fail" if i == 2 else ("weak" if i == 1 else "pass")) for i in range(1, 8)]
    check("verdict: a failed step drops there", tm.verdict_from_steps(fl)[:2] == ("DROP", 2))
    skip = [P(i, "skip" if i == 3 else "pass") for i in range(1, 8)]
    check("verdict: a skipped timing step (TIMELESS) is not weak", tm.verdict_from_steps(skip)[0] == "GO")
    T = lambda i, v, p, d, cz, f="long", r="R2": {"id": i, "title": i, "verdict": v, "p_score": p, "demand_level": d,  # noqa: E731
                                                  "s2_centred": cz, "format": f, "decided_at": None, "reason": "",
                                                  "route": r, "route_name": tm.PAGE_ROUTE[r], "kind": "TIMELESS"}
    ts = [T("a", "MAYBE", 90, 3, 0.2), T("b", "GO", 60, 1, 0.0), T("c", "GO", 70, 1, -0.1), T("d", "GO", 70, 2, -0.2),
          T("e", "GO", 70, 2, 0.1), T("f", "DROP", 99, 3, 0.5)]
    order = [t["id"] for t in sorted(ts, key=tm.order_key)]
    check("order: GO before MAYBE, then P, then demand, then the model's centred value",
          order == ["e", "d", "c", "b", "a", "f"], str(order))
    many = [T(f"g{i}", "GO", 80 - i, 2, 0.0) for i in range(5)] + [T(f"s{i}", "GO", 70 - i, 2, 0.0, "short") for i in range(6)]
    _, page = tm.select_for_page(many)
    check("page: at most 3 long cards and 4 Shorts; the rest go to Also checked with 'Page limit'",
          len(page["cards"]) == 3 and len(page["shorts"]) == 4
          and sum(1 for x in page["also_checked"] if x["step"] == "Page limit") == 4)
    import make_page as mp
    day = [T("tata", "GO", 80, 1, 0.0), T("theatre", "GO", 77, 3, 0.0), T("bank", "GO", 75, 2, 0.0),
           T("a2b", "GO", 70, 2, 0.0, r="R1"), T("tea", "MAYBE", 72, 2, 0.0, r="R1"), T("gta", "DROP", 60, 1, 0.0, r="R3")]
    day[-1]["decided_at"], day[-1]["reason"] = "Step 2 Gates", "G1 fit: only gamers"
    ordered, pg = tm.select_for_page(day)
    swapped = next((a for a in pg["also_checked"] if a["id"] == "bank"), {})
    check("page: route mix: when the 3 long cards share one route, the best GO from another route takes the third card",
          pg["cards"] == ["tata", "theatre", "a2b"] and "route mix" in swapped.get("reason", ""), str(pg["cards"]))
    sc = {"job": "A", "routes": tm.route_counts(ordered, pg, {"R1": {"ideas": 8, "note": ""}, "R2": {"ideas": 10, "note": ""},
                                                             "R3": {"ideas": 6, "note": "no Tamil wallet stake"}})}
    line = mp.routes_line(sc)
    check("page: the routes line never says 'nothing today' for a route with a GO or MAYBE cut by the page limit",
          "Tamil Nadu: 1 shown, 1 MAYBE not shown" in line and "India to Tamil: 2 shown, 1 GO not shown" in line
          and "World to Tamil: nothing today (no Tamil wallet stake)" in line, line)
    nosw = [T("a", "GO", 80, 1, 0.0), T("b", "GO", 79, 1, 0.0), T("c", "GO", 78, 1, 0.0, r="R1"), T("d", "GO", 70, 1, 0.0, r="R1")]
    o2, p2 = tm.select_for_page(nosw)
    l2 = mp.routes_line({"job": "A", "routes": tm.route_counts(o2, p2, {})})
    check("page: a route whose only GO was cut reads 'not shown', not 'nothing today'; no swap when routes mix",
          p2["cards"] == ["a", "b", "c"] and "Tamil Nadu: 1 shown, 1 GO not shown" in l2
          and p2["route_mix_swap"] is None, l2)
    check("page: Job B and other single-topic pages print no routes line", mp.routes_line({"job": "B", "routes": sc["routes"]}) == "")


# ------------------------------------------------------------------ candidates.json checks
def test_validation(tmpdir):
    import score_topics as st
    doc = example()
    check("checks: the bundled example has no errors", not tm.validate_candidates(doc) and not st.text_problems(doc))
    bad = copy.deepcopy(doc)
    del bad["candidates"][0]["drivers"]["D7"]
    bad["candidates"][1]["demand"]["level"] = 3
    bad["candidates"][1]["demand"]["outlier"] = None
    bad["candidates"][0]["value"]["why_it_works"] = ["no cite here"]
    bad["candidates"][2]["route"] = "R9"
    bad["candidates"][0]["timing"]["publish_by"] = "2026-11-01"
    errs = tm.validate_candidates(bad)
    want = ["drivers.D7", "demand.level is 3", "cite at least one source", "route must be", "publish_by is before"]
    check("checks: missing driver, inflated demand, missing cite, bad route and a past publish date are refused",
          all(any(w_ in e for e in errs) for w_ in want), "; ".join(errs[:6]))
    sure = copy.deepcopy(doc)
    sure["candidates"][0]["value"]["careful"] = "This is guaranteed to work."
    sure["candidates"][1]["value"]["viewer_gets"] = "They will definitely love it"
    tp = st.text_problems(sure)
    check("checks: certainty words are refused ('guaranteed', 'definitely')", len(tp) == 2, "; ".join(tp))
    ok_make_sure = not st.text_problems({"candidates": [{"id": "x", "careful": "We should make sure the numbers are right."}]})
    check("checks: 'make sure' is allowed", ok_make_sure)
    mism = copy.deepcopy(doc)
    mism["candidates"][0]["saturation"]["verdict"] = "OPEN GAP"
    p = Path(tmpdir) / "mismatch.json"
    p.write_text(json.dumps(mism, ensure_ascii=False), encoding="utf-8")
    rc, out = quiet(st.main, [str(p), "--out-dir", str(Path(tmpdir) / "mm"), "--no-log"])
    check("checks: a saturation verdict that does not match its numbers is refused", rc == 2 and "numbers give HOT" in out)


# ------------------------------------------------------------------ end to end
def test_end_to_end(tmpdir):
    import make_page as mp
    import score_topics as st
    out = Path(tmpdir) / "run"
    rc, txt = quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(out)])
    check("example: scores offline with exit 0", rc == 0, txt[-300:])
    sc = json.loads((out / "2026-11-14" / "scored.json").read_text(encoding="utf-8"))
    v = {t["id"]: (t["verdict"], t["decided_at_step"], t["format"], t["route"]) for t in sc["topics"]}
    check("example: T1 GO, T2 MAYBE at Step 2 (no primary source read yet), T3 MAYBE, T4 dropped at Step 2, T5 at Step 4",
          v["T1"][0] == "GO" and v["T2"][:2] == ("MAYBE", 2) and v["T3"][0] == "MAYBE" and v["T4"][:2] == ("DROP", 2)
          and v["T5"][:2] == ("DROP", 4), str(v))
    check("example: all 3 routes and one Short among the picks", {x[3] for x in v.values()} == {"R1", "R2", "R3"}
          and len(sc["page"]["shorts"]) == 1)
    t5 = next(t for t in sc["topics"] if t["id"] == "T5")
    check("example: T5's news angle is SKIP NEWS ANGLE (10% of the peak on day 2)", t5["timing"]["decision"] == "SKIP NEWS ANGLE")
    check("example: every passing long topic has a views range and the word Low", all(
        "Confidence: Low" in t["card"]["likely_views"] for t in sc["topics"] if t["verdict"] != "DROP"))
    rc, txt = quiet(mp.main, [str(out / "2026-11-14" / "scored.json"), "--out", str(out / "page.html")])
    page = (out / "page.html").read_text(encoding="utf-8")
    check("page: renders with exit 0", rc == 0, txt[-200:])
    check("page: no em or en dashes and no emojis", not mp.style_problems(page), "; ".join(mp.style_problems(page)))
    check("page: no certainty words", not re.search(r"\bguarantee|\bwill definitely|\bsure hit", page, re.I))
    i_src = page.find('<section class="box sources">')
    last_card = page.rfind('<article class="card"')
    check("page: one numbered source list, at the end", i_src > last_card > 0 and page.count('class="box sources"') == 1)
    check("page: at most 3 long cards", page.count('<article class="card"') <= 3)
    check("page: Also checked names the step each dropped topic stopped at",
          "Also checked" in page and "Step 2 Gates" in page and "Step 4 Saturation" in page)
    check("page: the card fields are there", all(x in page for x in ("Why it will work", "Curiosity point", "What viewers get",
                                                                      "Still hot on publish day?", "Enough for a long video?",
                                                                      "Likely views", "Careful", "Show details")))
    check("page: light and dark colour tokens, phone width", "prefers-color-scheme: dark" in page and "width=device-width" in page)
    check("page: P is a rough guide, with no 'Top fifth for us' claim, and the Details box says how P was tested",
          "Top fifth for us" not in page and "rough guide" in page and "blind scores of titles alone" in page
          and "no better than a coin" in page)
    check("page: plain words: 'Story strength', reasons as a list, no centred score or table codes outside the analyst line",
          "Story strength" in page and "Sit test" not in page and '<div class="ln"><b>Why it will work</b><ul>' in page
          and "agent 3" not in page and not re.search(r"centred score|lookup_spot_day|row k \d",
                                                       re.sub(r'<p class="meta">For the analyst:[^<]*</p>', "", page)), "")
    check("page: the footer says what 'still wanted' means, and Chat-style rough inputs carry a marker on the card",
          "Still wanted" in page and "Rough: web search only" in page)
    check("page: the listening line shows read, partly read or skipped, and opens to the full notes",
          '<details class="listen"><summary>Listening: YouTube comments:' in page and "Instagram: skipped" in page)
    longl = copy.deepcopy(example())
    longl["listening"]["reddit"] = "x" * 111
    check("checks: a listening line over 110 characters is refused (the page stays short)",
          any("listening" in e for e in tm.validate_candidates(longl)))
    gn = mp.link_text("https://news.google.com/rss/articles/CBMiwAFBVV95cUxQ?oc=5")
    check("page: long Google News links show short text", gn == "Google News link" and mp.link_text("https://www.bseindia.com/x") == "bseindia.com")
    dirty = copy.deepcopy(sc)
    dirty["topics"][0]["card"]["careful"] = "We check numbers \u2014 always \u2013 and smile \U0001F600."
    clean_page = mp.page_html(dirty)
    check("page: dashes and emojis in Claude's text are stripped", not mp.style_problems(clean_page))
    rows1 = (out / "prediction_log.csv").read_text(encoding="utf-8").count("\n")
    quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(out)])
    rows2 = (out / "prediction_log.csv").read_text(encoding="utf-8").count("\n")
    check("log: a rerun on the same day replaces its rows (no double counting)", rows1 == rows2 == 6, f"{rows1} {rows2}")
    import log_tool as lt
    quiet(lt.main, ["--out-dir", str(out), "--pick", "T1", "--run-date", "2026-11-14", "--video", "SAMPLELONG14"])
    quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(out)])
    logrows = lt.load(out / "prediction_log.csv")
    t1 = [r for r in logrows if r["topic_id"] == "T1"]
    check("log: a picked row survives a rerun", len(t1) == 1 and t1[0]["picked"] == "yes" and t1[0]["video_id"] == "SAMPLELONG14")
    none = copy.deepcopy(example())
    for c in none["candidates"]:
        c["flags"]["forecast"] = 1
    p = Path(tmpdir) / "none.json"
    p.write_text(json.dumps(none, ensure_ascii=False), encoding="utf-8")
    quiet(st.main, [str(p), "--out-dir", str(Path(tmpdir) / "none"), "--no-log"])
    sc2 = json.loads((Path(tmpdir) / "none" / "2026-11-14" / "scored.json").read_text(encoding="utf-8"))
    pg2 = mp.page_html(sc2)
    check("page: 'No topic for today' with the next dated peg when nothing passes",
          "No topic for today" in pg2 and "IPL 2027 mini-auction" in pg2 and '<article class="card"' not in pg2)
    check("page: the 'No topic for today' reason names the step where most ideas stopped",
          "stopped at Step 2 Gates" in pg2, re.sub(r"<[^>]+>", " ", pg2)[:0])


# ------------------------------------------------------------------ retrain
def test_retrain(tmpdir):
    import csv
    import retrain as rt
    import score_topics as st
    res = rt.recipe_checks(W)
    check("retrain: zero change reproduces the shipped quantiles, tail tables, calibration table and centre",
          res["all_ok"], f"max diffs {res['max_diff_stored']:.1e} {res['max_diff_random']:.1e}")
    out = Path(tmpdir) / "rt"
    out.mkdir()
    sample = SKILL / "assets" / "sample_table_data.csv"
    ex = example()["candidates"][0]

    def write_log(n, path):
        with open(path, "w", encoding="utf-8", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=st.LOG_COLUMNS)
            wr.writeheader()
            for i in range(n):
                r = {k: "" for k in st.LOG_COLUMNS}
                r.update(run_date="2026-01-01", topic_id=f"T{i}", title=f"sample {i}", format="long", pillar=ex["pillar"],
                         route=ex["route"], model_route="R1", vein=["money_systems", "other", "rise_fall"][i % 3],
                         picked="yes", video_id=f"SAMPLELONG{i + 1:02d}")
                for j, d in enumerate(tm.DRIVERS):
                    r[d] = (i + j) % 4
                for f_ in tm.FLAGS:
                    r[f_] = 0
                wr.writerow(r)
    write_log(5, out / "log5.csv")
    rc, txt = quiet(rt.main, ["--studio", str(sample), "--log", str(out / "log5.csv"), "--today", "2026-11-14",
                              "--out-dir", str(out / "o5")])
    new = json.loads((out / "o5" / "weights_2026-11-14.json").read_text(encoding="utf-8"))
    check("retrain: the SAMPLE Studio file is flagged with a WARNING", "WARNING: SAMPLE file" in txt, txt[:200])
    check("retrain: 5 logged videos on the SAMPLE file take the fewer-than-12 path (coefficients unchanged, usual views updated)",
          rc == 0 and "Fewer than 12" in txt and new["long"]["coefficients"] == W["long"]["coefficients"]
          and new["channel_medians_views_column"] == "Engaged views", txt[-300:])
    write_log(13, out / "log13.csv")
    rc, txt = quiet(rt.main, ["--studio", str(sample), "--log", str(out / "log13.csv"), "--today", "2026-11-14",
                              "--out-dir", str(out / "o13"), "--dry-run"])
    check("retrain: 13 logged videos run the full fit (lambda chosen by leave-one-out, 5% rule applied)",
          rc == 0 and "Lambda" in txt and ("Not accepted" in txt or "Anchors" in txt), txt[-400:])


# ------------------------------------------------------------------ code rules
ALLOWED = {"argparse", "ast", "base64", "copy", "csv", "datetime", "email", "hashlib", "html", "importlib", "io", "json", "math",
           "os", "platform", "random", "re", "shutil", "statistics", "subprocess", "sys", "tempfile", "time", "tokenize", "traceback",
           "urllib", "xml", "pathlib", "contextlib", "tf_common", "tf_model", "score_topics", "make_page", "log_tool", "brief", "api_listen",
           "retrain", "collect_signals", "collect_comments", "youtube_supply", "env_check", "calibrate_scorer"}
OPTIONAL = {"yt_dlp", "playwright"}


def fstring_312_only(src):
    """Same logic as research/fstring311_check.py: f-strings that parse only on Python 3.12+ (needs 3.12 to run)."""
    if not hasattr(tokenize, "FSTRING_START"):
        return None
    bad, stack = [], []
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.FSTRING_START:
            stack.append([tok.string.lstrip("rRfFbB"), 0])
        elif tok.type == tokenize.FSTRING_END and stack:
            stack.pop()
        elif stack:
            q, depth = stack[-1]
            if tok.type == tokenize.OP and tok.string == "{":
                stack[-1][1] += 1
            elif tok.type == tokenize.OP and tok.string == "}":
                stack[-1][1] -= 1
            elif depth > 0 and tok.type == tokenize.STRING:
                if tok.string.lstrip("rRbBuU").startswith(q[0]) or "\\" in tok.string:
                    bad.append(tok.start[0])
    return bad


def test_code():
    scripts = sorted((SKILL / "scripts").glob("*.py"))
    syn, fs, imp = [], [], []
    for p in scripts:
        src = p.read_text(encoding="utf-8")
        try:
            tree = ast.parse(src, feature_version=(3, 11))
        except SyntaxError as e:
            syn.append(f"{p.name}: {e}")
            continue
        b = fstring_312_only(src)
        if b:
            fs.append(f"{p.name}: lines {b}")
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name.split(".")[0] for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module.split(".")[0]]
            for n in names:
                if n in OPTIONAL:
                    ok_try = any(isinstance(t, ast.Try) and any(node is x for x in ast.walk(t)) for t in ast.walk(tree))
                    if not ok_try:
                        imp.append(f"{p.name}: {n} imported outside a try block")
                elif n not in ALLOWED:
                    imp.append(f"{p.name}: {n} is not standard library")
    check(f"code: Python 3.11 syntax (ast feature_version) in all {len(scripts)} scripts", not syn, "; ".join(syn))
    fsr = fstring_312_only("x = 1\n")
    check("code: no Python 3.12-only f-strings", not fs, "; ".join(fs) if fs else ("skipped: needs Python 3.12+" if fsr is None else ""))
    check("code: standard library only; yt_dlp and playwright only inside try blocks", not imp, "; ".join(imp))
    leaks, ctrl = [], []
    for p in SKILL.rglob("*"):
        if p.is_file() and p.suffix in (".py", ".json", ".html", ".csv", ".md"):
            t = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", t):
                if not m.group(0).endswith((".png", ".jpg")):
                    leaks.append(f"{p.name}: {m.group(0)}")
            if re.search(r"(?:AIza[0-9A-Za-z_-]{30,}|apify_api_[0-9A-Za-z]{10,}|sk-[A-Za-z0-9]{20,})", t):
                leaks.append(f"{p.name}: looks like an API key")
            if any(ch in t for ch in "\x00\x07\x08\x0b\x0c"):
                ctrl.append(p.name)
    check("code: no email addresses or API keys anywhere in the skill", not leaks, "; ".join(leaks[:5]))
    check("code: no stray control characters (for example a backspace inside a regex)", not ctrl, ", ".join(ctrl))


def test_parsers():
    import collect_signals as cs
    rss = ("<rss xmlns:ht='https://trends.google.com/trending/rss'><channel><item><title>gold rate</title>"
           "<ht:approx_traffic>2000+</ht:approx_traffic><pubDate>Fri, 13 Nov 2026 10:00:00 +0530</pubDate>"
           "<ht:news_item><ht:news_item_title>Gold falls</ht:news_item_title><ht:news_item_url>https://x</ht:news_item_url>"
           "<ht:news_item_source>Paper</ht:news_item_source></ht:news_item></item></channel></rss>")
    it = cs.parse_trends(rss)
    check("parsers: Trends RSS item, traffic and date are read", it and it[0]["title"] == "gold rate"
          and cs.traffic_number(it[0]["traffic"]) == 2000 and it[0]["date"] == "2026-11-13")
    days = [(f"2026-10-{d:02d}", v) for d, v in zip(range(1, 31), [100] * 20 + [150, 300, 900, 2000, 1500, 1000, 800, 600, 500, 450])]
    s = cs.curve_stats(days)
    # climb days count days at least 10% of the spike above the baseline (03): 300 and 900 count, 150 does not
    check("parsers: the Wikipedia curve gives peak, days since peak, today's share, day-2 share and climb days",
          s["peak_views"] == 2000 and s["days_since_peak"] == 6 and abs(s["share_of_peak_today"] - 0.225) < 1e-9
          and abs(s["day2_share"] - 0.5) < 1e-9 and s["rise_days"] == 2 and s["status"] == "past_peak", str(s))


def test_fixes(tmpdir):
    import collect_comments as cc
    import collect_signals as cs
    import env_check as ec
    import log_tool as lt
    import score_topics as st
    import urllib.error
    import youtube_supply as ys
    import calibrate_scorer as cal
    # A7 merge: a wiki-only call keeps the A3 sections of the same day
    out = Path(tmpdir) / "sig"
    run = out / "2026-11-14"
    run.mkdir(parents=True)
    tc.write_json(run / "signals.json", {"run_date": "2026-11-14", "trends": {"IN": [{"title": "gold rate", "traffic": "2000+"}]},
                                          "news": {"ta_top": {"items": [], "n_items": 0}}, "reddit": {"Chennai": []},
                                          "wiki": {"en:Old": {"stats": None}}, "status": {"trends_IN": "ok", "reddit_Chennai": "ok"}})
    quiet(cs.main, ["--skip", "trends,news,reddit", "--wiki", "en:Tata_Sons", "--offline", "--out-dir", str(out),
                    "--run-date", "2026-11-14"])
    sg = json.loads((run / "signals.json").read_text(encoding="utf-8"))
    check("signals: a wiki-only call (step A7) keeps the same day's Trends, News, Reddit and older Wikipedia curves",
          sg["trends"].get("IN") and "ta_top" in sg["news"] and "Chennai" in sg["reddit"] and "en:Old" in sg["wiki"]
          and sg["status"].get("trends_IN") == "ok" and "wiki_en:Tata_Sons" in sg["status"], str(sg.get("status")))
    # run date: TF_RUN_DATE keeps one run folder past midnight
    old = os.environ.get("TF_RUN_DATE")
    os.environ["TF_RUN_DATE"] = "2026-11-14"
    try:
        pth = tc.Paths(out_dir=str(out))
        ok_env = pth.date == "2026-11-14" and pth.run_dir.name == "2026-11-14"
    finally:
        if old is None:
            os.environ.pop("TF_RUN_DATE", None)
        else:
            os.environ["TF_RUN_DATE"] = old
    nxt = tc.Paths(date="2026-11-15", out_dir=str(out))
    check("run date: TF_RUN_DATE sets the run folder, and the newest run file of the last 2 days is found after midnight",
          ok_env and (tc.newest_run_file(nxt, "signals.json") or Path("none")).resolve() == (run / "signals.json").resolve())
    # a refused connection stops that host after one call
    F = tc.Fetcher(Path(tmpdir) / "fc")
    real = tc.urllib.request.urlopen
    calls = []

    def refuse(*a, **k):
        calls.append(1)
        raise urllib.error.URLError(ConnectionRefusedError(10061, "refused"))
    tc.urllib.request.urlopen = refuse
    try:
        r1 = F.get("https://example.invalid/a")
        r2 = F.get("https://example.invalid/b")
    finally:
        tc.urllib.request.urlopen = real
    check("fetcher: after a refused connection the host is stopped (1 call, not the whole cap)",
          len(calls) == 1 and not r1["ok"] and "stopped" in (r2.get("error") or ""), str(r2))
    # Instagram: the question names a plan inside the cap and its own cost
    plan = cc.capped_plan(10, 50, 2.30)
    rc, txt = quiet(cc.instagram_plan, 10, 50, 2.30)
    check("instagram: 10 x 50 at 2.30 USD per 1,000 is cut to 4 reels x 50 (about 0.46 USD) and the question says so",
          plan[:3] == (4, 50, 200) and abs(plan[3] - 0.46) < 1e-9 and "4 reels x 50 comments, about 0.46 USD" in txt
          and "about 0.50 USD" not in txt, txt[-250:])
    # comments: themes skip stock and forex chatter; picks go round-robin
    v = {"id": "x", "title": "t", "channel": "c", "view_count": 1, "comments": [
        {"text": "attending forex trading classes is expensive", "likes": 9, "by_owner": False},
        {"text": "ITC @260 vaangi 280 ku vithu", "likes": 9, "by_owner": False},
        {"text": "milk price hike again, cylinder also", "likes": 1, "by_owner": False}]}
    th = cc.analyse(v, "g")["themes"]
    check("comments: forex classes and stock trades are kept out of the price-rise and brand-ownership themes",
          th.get("price_rise_cost_of_living", {}).get("comments") == 1 and "brand_ownership_map" not in th, str(list(th)))
    rr = cc.round_robin([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16]], 12)
    check("comments: every channel gets a video before any gets a second (the 8th channel is read)",
          rr[:8] == [1, 3, 5, 7, 9, 11, 13, 15] and 15 in rr and len(rr) == 12)
    # supply: English channels shown in Tamil are not Tamil supply; Tamil-script aliases count; top list on topic
    rows = [{"title": "டாடா இந்தியாவை எவ்வாறு", "channel": "Business Casual", "view_count": 2000000, "duration": 900},
            {"title": "TATA Sons: டாடா தலைவர்", "channel": "Vikatan TV", "view_count": 27000, "duration": 900},
            {"title": "டாடா சால்ட் கதை", "channel": "Tamil Biz", "view_count": 5000, "duration": 900},
            {"title": "Oruvan Oruvan Video Song Tamil", "channel": "Sun Music", "view_count": 28000000, "duration": 300}]
    b1 = ys.block(rows, ["tata"], 180)
    b2 = ys.block(rows, ["tata", "டாடா"], 180)
    check("supply: English channels shown in Tamil never count; a Tamil-script alias finds Tamil titles; songs are off topic",
          b1["n_tamil"] == 1 and b2["n_tamil"] == 2 and not ys.is_tamil_supply(rows[0]) and
          not any(r["channel"] == "Sun Music" for r in ys.on_topic(rows, ["tata", "டாடா"], 180)), f"{b1} {b2}")
    # snapshot age from the date in line 1, not the file time
    sk = Path(tmpdir) / "sk"
    (sk / "references").mkdir(parents=True)
    (sk / "references" / "past_videos_snapshot.md").write_text("# NukeIt past videos snapshot (2026-10-01)\n", encoding="utf-8")
    (sk / "references" / "do_not_pitch.md").write_text("# no date here\n", encoding="utf-8")
    import datetime as _dt
    ages = ec.snapshot_age(sk, _dt.date(2026, 11, 14))
    check("env_check: snapshot age comes from the date in line 1 (44 days), so a fresh clone still warns",
          ages["past_videos_snapshot.md"] == 44.0 and ages["do_not_pitch.md"] is not None and ages["do_not_pitch.md"] < 1)
    # Chat prediction logs can be imported into the repo log
    main_log, chat_log = Path(tmpdir) / "main.csv", Path(tmpdir) / "chat.csv"
    lt.save(main_log, [{"run_date": "2026-11-14", "topic_id": "T1", "verdict": "GO", "p_score": 70, "picked": "yes"}])
    lt.save(chat_log, [{"run_date": "2026-11-14", "topic_id": "T1", "verdict": "GO", "p_score": 70},
                       {"run_date": "2026-11-20", "topic_id": "T1", "verdict": "MAYBE", "p_score": 60}])
    rc, txt = quiet(lt.main, ["--log", str(main_log), "--import", str(chat_log)])
    merged = lt.load(main_log)
    check("log: --import adds a Chat log's new rows and keeps the rows already here",
          rc == 0 and len(merged) == 2 and merged[0]["picked"] == "yes", txt)
    # scorer calibration: offsets from blind anchor scores, applied by score_topics.py
    rows_a = cal.anchors()
    exact = {r["item_id"]: {d: int(round(float(r[d]))) for d in tm.DRIVERS} for r in rows_a}
    off0, n0, pr0 = cal.offsets_from(exact, rows_a)
    high = {k: {d: 3 for d in tm.DRIVERS} for k in exact}
    off3, _, _ = cal.offsets_from(high, rows_a)
    few, _, prf = cal.offsets_from(dict(list(exact.items())[:10]), rows_a)
    check("calibration: 45 anchors give small offsets for the labellers' own scores, positive ones for a generous scorer, "
          "and too few anchors are refused", n0 == 45 and not pr0 and max(abs(x) for x in off0.values()) < 0.5
          and min(off3.values()) > 0 and few is None and prf)
    offf = Path(tmpdir) / "offsets.json"
    offf.write_text(json.dumps({"offsets": {d: 0.3 for d in tm.DRIVERS}}), encoding="utf-8")
    rc, txt = quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(Path(tmpdir) / "off"),
                              "--no-log", "--scorer-offsets", str(offf)])
    so = json.loads((Path(tmpdir) / "off" / "2026-11-14" / "scored.json").read_text(encoding="utf-8"))
    t1 = next(t for t in so["topics"] if t["id"] == "T1")
    check("calibration: score_topics.py --scorer-offsets lowers P by the offsets and records the raw score",
          rc == 0 and t1["scorer_offsets_used"] and abs((t1["p_score_raw"] - t1["p_score"]) - 10.0) < 1e-6, txt[-200:])
    check("sources: the timing study is named as report 03, not an agent",
          all("agent" not in m["publisher"] for m in tm.model_sources(W)))


def test_round2(tmpdir):
    """Review round 2 fixes."""
    import make_page as mp
    import retrain as rt
    import score_topics as st
    import youtube_supply as ys
    ms = tm.model_sources(W)
    paths_ok = all((SKILL / m["file"].split(" (")[0].replace(tm.SKILL_FILE_PREFIX, "", 1)).is_file()
                   and m["file"].startswith(".claude/skills/nukeit-topic-finder/") for m in ms)
    check("sources (round 2): model source files carry the skill folder path, and the files exist", paths_ok,
          str([m["file"] for m in ms]))
    m2 = next(m for m in ms if m["id"] == "M2")["title"]
    check("sources (round 2): the timing source says which tables were tested on later months and which were not",
          "day-2 table" in m2 and "type-only" in m2 and "not tested" in m2, m2)
    check("score (round 2): without scorer offsets the Step 7 label says the bands are rough",
          "rough" in tm.score_step(60, calibrated=False)["label"] and "rough" not in tm.score_step(60)["label"])
    face = ('<article><div class="ln"><b>Careful</b>revenue needs MCA filings</div>'
            '<details><summary>Show details</summary>TIDCO 27.88%</details></article>')
    jp = mp.jargon_problems(face)
    check("plain words (round 2): jargon on a card face is flagged, the same word inside Details is not",
          any("'MCA'" in j for j in jp) and not any("TIDCO" in j for j in jp), str(jp))
    # Shorts line when Job A asked for both formats and none passed
    out = Path(tmpdir) / "r2"
    doc = example()
    doc["candidates"] = [c for c in doc["candidates"] if c["id"] in ("T1", "T2")]   # T3 is a Short; T4 and T5 become Shorts
    cf = Path(tmpdir) / "r2_cands.json"
    cf.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    rc, txt = quiet(st.main, [str(cf), "--out-dir", str(out), "--no-log"])
    sc = json.loads((out / "2026-11-14" / "scored.json").read_text(encoding="utf-8"))
    page = mp.page_html(sc)
    check("page (round 2): with no Short among the ideas, Job A says 'No Shorts today' with the reason",
          rc == 0 and "No Shorts today (none was checked)" in page, txt[-200:])
    check("scored.json (round 2): the candidates file path names no local user folder",
          not os.path.isabs(sc.get("candidates_file", "")) and "Users" not in sc.get("candidates_file", ""),
          sc.get("candidates_file", ""))
    # the log keeps the offset values, and retrain reads them back
    offs = {d: 0.25 for d in tm.DRIVERS}
    cell = st.offsets_cell(offs)
    back, note = rt.row_offsets({"scorer_offsets": cell})
    old, onote = rt.row_offsets({"scorer_offsets": "yes"})
    check("log (round 2): the prediction log stores the scorer offsets as JSON and retrain.py reads them back",
          back == offs and not note and old is None and "not logged" in onote, cell)
    ex = {d: 2 for d in tm.DRIVERS}
    ex.update({f: 0 for f in tm.FLAGS})
    ex.update(pillar="P1", route="R1", vein="other")
    x0, x1 = tm.build_features(ex, W), tm.build_features(ex, W, back)
    i1 = W["features"].index("D1")
    check("retrain (round 2): build_features with logged offsets puts each row back on the calibrated scale",
          abs((x0[i1] - x1[i1]) - 0.25) < 1e-9)
    # outlier cache
    cache = Path(tmpdir) / "ycache" / "yt_search"
    S = ys.Searcher(cache.parent, ys.Budget(cache.parent, 12), offline=True)
    cfile = ys._outlier_cache_file(S, "abcDEF12345")
    cfile.parent.mkdir(parents=True, exist_ok=True)
    cfile.write_text(json.dumps({"t": 0, "result": {"video_id": "abcDEF12345", "ok": True, "views": 300000, "usual": 100000,
                                                     "multiple": 3.0, "date": "2026-10-01", "title": "t", "channel": "c"}}),
                     encoding="utf-8")
    r = ys.outlier_check(S, "abcDEF12345", "2026-11-14")
    check("supply (round 2): --outlier results are cached by video id and read offline, with the age worked out",
          r.get("from_cache") and r.get("counts") is True and r.get("age_days") == 44 and S.budget.used == 0, str(r))


def test_round3(tmpdir):
    """Review round 3 fixes."""
    import make_page as mp
    doc, c = base_candidate()
    src = {s["id"]: s for s in doc["sources"]}
    good = {"id": "SX", "title": "Exact rules page we read", "date": "2026-11-14", "url": "https://www.example.gov.in/rules/page"}
    bare = {"id": "SY", "title": "Regulator home page", "date": "2026-11-14", "url": "https://www.example.gov.in"}
    todo = {"id": "SZ", "title": "Company filings, to read during research", "date": "2026-11-14",
            "url": "https://www.example.com/filings"}
    flag = dict(good, id="SW", read=False)
    smap = dict(src, SX=good, SY=bare, SZ=todo, SW=flag)

    def ev(ids, sources=smap):
        cc = copy.deepcopy(c)
        cc["data"]["primary_source_ids"] = ids
        return tm.evaluate_topic(cc, doc["run_date"], W, sources=sources)

    capped = {i: ev([i]) for i in ("SY", "SZ", "SW")}
    check("gates (round 3): a GO whose only primary source is a bare homepage, 'to read during research' or read false "
          "becomes MAYBE at Step 2", ev(["SX"])["verdict"] == "GO"
          and all(t["verdict"] == "MAYBE" and t["decided_at_step"] == 2 for t in capped.values()),
          str({k: (t["verdict"], t["decided_at_step"]) for k, t in capped.items()}))
    check("gates (round 3): one read primary source among unread ones is enough for GO, and old callers (no sources) "
          "are unchanged", ev(["SY", "SX"])["verdict"] == "GO" and ev(["SY"], None)["verdict"] == "GO")
    check("gates (round 3): the capped card says plainly that we have not read a primary source yet",
          "not read a primary source" in capped["SY"]["card"]["careful"]
          and capped["SY"]["steps"][1]["gates"]["G3_data"] == "pass (primary not read)", capped["SY"]["card"]["careful"])
    bad = copy.deepcopy(doc)
    bad["sources"][0]["read"] = "no"
    bad["candidates"][0]["timing"] = {"kind": "NOW", "peg": "x", "peg_date": "2026-11-12", "publish_by": "2026-11-28",
                                      "peg_type": "business", "status": "past_peak", "days_since_peak": 3,
                                      "share_of_peak_today": 0.5, "measured": True, "peak_date": "11 Nov"}
    errs = tm.validate_candidates(bad)
    check("checks (round 3): a source 'read' that is not true or false, and a peak_date that is not a date, are refused",
          any(".read must be" in e for e in errs) and any("peak_date" in e for e in errs), "; ".join(errs)[:300])
    # the before-the-news guard counts from the curve's own peak date
    t = {"kind": "NOW", "peg": "x", "peg_date": "2026-11-14", "publish_by": "2026-11-28", "peg_type": "business",
         "status": "past_peak", "days_since_peak": 2, "share_of_peak_today": 0.6, "measured": True,
         "wiki_peak_views": 50000, "peak_over_baseline": 20.0}
    ra = tm.timing_call(t, "2026-11-14", W)
    rb = tm.timing_call(dict(t, peak_date="2026-11-12"), "2026-11-14", W)
    rc_ = tm.timing_call(dict(t, peak_date="2026-11-11"), "2026-11-14", W)
    check("timing (round 3): a peak 3 days before the news is held (peak_date given, or worked out from the curve's last "
          "day, the day before the run); a 2-day gap is not", ra["curve_before_peg"] and rc_["curve_before_peg"]
          and not rb["curve_before_peg"] and any(tm.date_words("2026-11-11") in n for n in ra["notes"]),
          str((ra["curve_before_peg"], rb["curve_before_peg"], rc_["curve_before_peg"], ra["notes"][:1])))
    small = tm.timing_call({"kind": "NOW", "peg": "x", "peg_date": "2026-11-12", "publish_by": "2026-11-28",
                            "peg_type": "business", "status": "rising", "measured": True, "wiki_peak_views": 2266,
                            "peak_over_baseline": 26.98}, "2026-11-14", W)
    lab = mp.when_label({"kind": "NOW", "publish_by": "2026-11-28", "timing": small})
    check("page (round 3): a too-small news curve is labelled 'TIMELESS, news hook' and told as a timeless story, "
          "not 'NOW' plus 'so it is timeless'", lab == "TIMELESS, news hook (publish by " + tm.date_words("2026-11-28") + ")"
          and "timeless story" in small["plain"] and "so it is timeless" not in small["plain"], lab + " | " + small["plain"])
    top = mp.top_line({"summary": {"shown_go": 2, "shown_maybe": 1, "shown_now": 2, "shown_timeless": 1, "shown_news_hook": 2},
                       "run_date": "2026-11-14", "page": {"shorts": []}, "job": "A", "formats": "long", "model_version": "v1.2"})
    check("page (round 3): the top line counts a news-hook topic as timeless", "3 timeless (2 with a news hook)" in top
          and "tied to news" not in top, top)
    g = copy.deepcopy(c)
    g["drivers"]["D2"]["score"] = 1
    st_, _, _ = tm.gate_step(g, "long")
    also = mp.also_html([{"id": "T9", "title": "X", "step": "Step 2 Gates", "reason": st_["reason"]}], mp.Cites(doc["sources"]))
    check("plain words (round 3): a G1 drop reads 'not about our viewers' own money or life' on the page, with no gate "
          "code or 'self-relevance'", "own money or life" in also and "G1 fit" not in also and "self-relevance" not in also
          and not mp.jargon_problems(also), also)
    check("plain words (round 3): 'wallet stake' on a card face is flagged",
          any("wallet stake" in j for j in mp.jargon_problems("<p>no Tamil wallet stake</p>")))
    m2 = next(m for m in tm.model_sources(W) if m["id"] == "M2")["title"]
    check("sources (round 3): the timing source gives the day-2 test as ranking (lasting above fading), not 'right' 84 in 100",
          "right about" not in m2 and "lasting trend above a fading one" in m2, m2)
    import collect_comments as cc
    sample = [{"text": "Super explanation anna, please make a video on gold", "likes": 40, "by_owner": False},
              {"text": "Thanks for watching!", "likes": 5, "by_owner": True},
              {"text": "Join my Telegram group for 100% profit tips", "likes": 0, "by_owner": False},
              {"text": "Call 98765 43210 for loans", "likes": 0, "by_owner": False},
              {"text": "Visit https://example.com/x", "likes": 0, "by_owner": False},
              {"text": "Super explanation anna,  please make a video on gold", "likes": 1, "by_owner": False},
              {"text": "A2B sold for \u20b91,600 crore? 10000000 rupees is huge", "likes": 3, "by_owner": False}]
    kept, dropped = cc.real_viewer_filter(sample)
    check("comments (round 3): only real viewers count: the uploader, exact copies, links, phone numbers and promotion "
          "are left out; a comment with rupee numbers stays", len(kept) == 2 and dropped == {"uploader": 1, "empty": 0,
          "duplicate": 1, "link_or_promo": 3}, f"{[c['text'][:20] for c in kept]} {dropped}")


def test_round4(tmpdir):
    """Fixes after the first claude.ai test (15 Nov 2026)."""
    import make_page as mp
    import score_topics as st
    doc, c = base_candidate()

    peg = "Bodhi Tree to buy most of A2B for $180 million"
    agreed = "The deal is agreed, not closed; we check it has closed before we publish [S1]."

    def stage(title, stage_="agreed", careful=agreed, d8=None, drop=False):
        d = copy.deepcopy(doc)
        cc = copy.deepcopy(c)
        cc["title"] = title + " | In Tamil"
        cc["timing"]["peg"] = peg if stage_ != "not a deal" else cc["timing"]["peg"]
        cc["value"]["careful"] = careful if stage_ != "not a deal" else cc["value"]["careful"]
        cc["value"]["stage"] = stage_
        if drop:
            del cc["value"]["stage"]
        if d8 is not None:
            cc["drivers"]["D8"]["why"] = d8
        d["candidates"] = [cc]
        return st.stage_problems(d), st.stage_checks(d)

    normal = ["Why Jio Took Over Your Data Habit", "How Reels Took Over Tamil Cinema", "Why Every Shop Now Runs on UPI",
              "Your Metro Now Runs Till Midnight. Who Pays?", "Why Indians Have Bought More Gold Than Ever",
              "How Amul Now Controls 40% of India's Butter", "How AI Takes Over Your Job", "Who Really Owns Tata?",
              "Quick Commerce Takes Over Your Kirana's Customers", "Who Now Controls Your Gold Loan Rate?",
              "Tamil Nadu Has Bought Into EVs. Why?", "Jio vandhu ellaa data-vum took over pannidichu"]
    over = ["James Murdoch's Firm Now Owns Most of A2B", "Murdoch Took Over A2B", "Murdoch Takes Over A2B",
            "A2B Is Now Owned by Murdoch's Firm", "Murdoch's Firm Acquires A2B", "Murdoch's Firm Acquired A2B",
            "Murdoch's Firm Bought A2B for \u20b91,600 Crore", "Murdoch Has Taken Control of A2B",
            "Murdoch Now Has Control of A2B", "A2B Now Belongs to Murdoch", "Murdoch's Son: The New Owner of A2B",
            "Murdoch Firm Completes A2B Buy", "Murdoch's firm took-over A2B", "Murdoch now  owns A2B",
            "Murdoch A2B-ah vaangitaaru", "A2B ippo Murdoch kaila", "A2B-oda pudhu owner Murdoch",
            "A2B Sold to Murdoch's Firm", "Bodhi Tree Now Holds Most of A2B", "Murdoch Owns Most of A2B",
            "Murdoch Controls A2B", "Murdoch Took Control of A2B", "Murdoch Purchased A2B", "Murdoch Buys A2B",
            "Murdoch Snaps Up A2B", "A2B Is Now Under Murdoch", "Murdoch Owns A2B Now", "Bodhi Tree Holds 51% of A2B"]
    safe = ["Murdoch's Son's Firm Is Taking Control of A2B", "Murdoch's Firm Is Buying A2B",
            "Murdoch's Firm Agreed to Pay \u20b91,600 Crore for A2B", "Why Pay \u20b91,600 Crore for a Sweet Shop?",
            "Who Will Own A2B?"]
    fb = [x for x in normal if stage(x, "not a deal")[0]]
    check("stage (review of 1.0.1): an idea marked 'not a deal' is never blocked, so normal titles like 'How Reels Took "
          "Over Tamil Cinema' pass", not fb, str(fb))
    miss = [x for x in over if not stage(x)[0]]
    check("stage (claude.ai test and confirmation): with value.stage 'agreed', 28 ways to overclaim the deal are refused "
          "('Now Owns', 'Acquires', 'Buys', 'Owns Most of', 'Took Control of', Tanglish 'vaangitaaru')", not miss, str(miss))
    blocked = [x for x in safe if stage(x)[0]]
    check("stage (claude.ai test): agreed-stage wording ('Is Taking Control of', 'Is Buying', 'Agreed to Pay', 'Who Will "
          "Own') passes", not blocked, str(blocked))
    over2 = ["Murdoch Takes Control of A2B", "Murdoch Gains Control of A2B", "Murdoch Grabs A2B", "A2B Sold for \u20b91,600 Crore",
             "A2B Is Now Murdoch's", "A2B Under Murdoch: What Changes?", "A2B's New Majority Owner: Murdoch",
             "Murdoch Closes \u20b91,600 Crore A2B Deal", "After Murdoch's Takeover, Will A2B Sweets Change?",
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
    quiet_ = [hint("Gold fell by more than \u20b95,000 in 5 days", why=["Swiggy's customer acquisition cost is about \u20b9500 [S1]"]),
              hint("Banks push loan customers to sell insurance"), hint("Who buys gold in Diwali"),
              hint("Tata Trusts hold a 66% stake in Tata Sons"), hint("Why ads sell the brand, not the product")]
    silent = [x for x in loud if not hint(x)]
    check("check lines (final review of 1.0.1): a 'not a deal' idea gets a check line on real deal pegs ('Zomato buys "
          "Blinkit', 'picks up 51% in') and none on everyday buying words", not silent and not any(quiet_),
          f"silent {silent}; noisy {[q[:1] for q in quiet_ if q]}")
    slip, _ = stage("James Murdoch's Firm Now Owns Most of A2B", careful="Agreed on 12 Nov, not closed yet [S1].",
                    d8="Murdoch now controls A2B", drop=True)
    soft_p, soft_c = stage("James Murdoch's Firm Now Owns Most of A2B", "not a deal")
    d_soft = copy.deepcopy(doc)
    cs = copy.deepcopy(c)
    cs["title"], cs["timing"]["peg"], cs["value"]["stage"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil", peg, "not a deal"
    d_soft["candidates"] = [cs]
    check("stage (confirmation): a missing value.stage is refused (the realistic A2B slip); 'not a deal' on a real deal "
          "is not blocked but prints a check line", slip and "missing" in slip[0] and not st.stage_problems(d_soft)
          and st.stage_checks(d_soft) and not soft_p, f"{slip[:1]} {st.stage_checks(d_soft)[:1]}")
    check("stage (review of 1.0.1): 'Now Owns' passes only with value.stage 'closed' and Careful citing a source in the "
          "list ([S99] is refused); a finished-deal word in a driver why or in Careful is caught; 'talks' refuses 'Is "
          "Buying'; 'proposed' refuses 'Now Must'; 'in force' passes; a bad stage value is refused",
          not stage("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S1].")[0]
          and stage("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S99].")[0]
          and stage("Murdoch's Firm Is Taking Control of A2B", d8="Rupert Murdoch's son now controls A2B")[0]
          and stage("Murdoch's Firm Is Taking Control of A2B", careful="Bodhi Tree now owns 51% [S1].")[0]
          and stage("Murdoch's Firm Is Buying A2B", "talks", "Only talks so far [S1].")[0]
          and stage("Every Jeweller Now Must Show Wastage", "proposed", "A draft rule [S1].")[0]
          and not stage("From 1 Nov, Every Jeweller Must Show Wastage", "in force", "In force from 1 Nov [S1].")[0]
          and stage("Murdoch's Firm Is Buying A2B", "done")[0])
    dc = copy.deepcopy(doc)
    dc["candidates"][0]["value"]["why_it_works"] = ["Gold is the top thing Tamil viewers ask us to explain [S99]"]
    check("checks (review of 1.0.1): an inline [S#] that is not in the sources list is refused",
          any("S99" in e for e in st.cite_problems(dc)) and not st.cite_problems(doc), str(st.cite_problems(dc)))
    crash = []
    for weird in (5, True, 1.5, None, "x", [[1]], {"a": 1}, [1, 2]):
        for fn in (st.stage_problems, st.stage_checks, st.text_problems, st.cite_problems):
            try:
                fn({"candidates": weird})
                fn(weird)
            except Exception as e:  # noqa: BLE001
                crash.append(f"{fn.__name__} {weird!r}: {e!r}")
    lst = Path(tmpdir) / "list_candidates.json"
    lst.write_text("[1, 2]", encoding="utf-8")
    rc_l, txt_l = quiet(st.main, [str(lst), "--out-dir", str(Path(tmpdir) / "lst"), "--no-log"])
    check("checks (review of 1.0.1): malformed candidates never crash the text checks, and a top-level list exits 2",
          not crash and rc_l == 2 and "one JSON object" in txt_l, "; ".join(crash) + " | " + txt_l[-200:])
    d = copy.deepcopy(doc)
    d["candidates"][0]["title"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil"
    d["candidates"][0]["timing"]["peg"] = peg
    d["candidates"][0]["value"]["stage"] = "agreed"
    f = Path(tmpdir) / "stage_candidates.json"
    f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    rc, txt = quiet(st.main, [str(f), "--out-dir", str(Path(tmpdir) / "stage"), "--no-log"])
    check("stage (claude.ai test): score_topics.py exits 2 on the claude.ai A2B title with value.stage 'agreed'",
          rc == 2 and "'Now Owns'" in txt and "value.stage is 'agreed'" in txt, txt[-300:])
    own = SKILL / "model" / "scorer_offsets.json"
    off, probs = st.load_offsets(own)
    meta = json.loads(own.read_text(encoding="utf-8")) if own.is_file() else {}
    repo_copy = (tc.find_repo(Path.cwd(), SKILL) or Path("/nonexistent")) / "channels" / "nukeit" / "research" / \
        "topic_finder" / "scorer_offsets.json"
    same = True
    if repo_copy.is_file():
        same = json.loads(repo_copy.read_text(encoding="utf-8")).get("offsets") == meta.get("offsets")
    check("offsets (claude.ai test): the skill ships Claude Opus 5.5 scorer offsets that load, and they match the repo's "
          "copy when the repo is here", off is not None and not probs and "Opus 5.5" in meta.get("scorer", "") and same,
          f"{probs} {meta.get('scorer')} same={same}")
    links = [mp.source_where(x) for x in ("https://www.dtnext.in/news/x", "HTTPS://Example.com/x", "www.dtnext.in/news/x")]
    files = [mp.source_where(x) for x in ("references/channel_card.md; references/do_not_pitch.md",
                                          ".claude/skills/nukeit-topic-finder/model/weights.json (timing block)",
                                          "channel_card.md", "topic_finder research, 04_listening.md")]
    notes = [mp.source_where(x) for x in ("chat web search notes, 15 Nov 2026", "to read during research",
                                          "joint statement, not yet located", "Tata/Mistry dispute notes", "50/50 split notes",
                                          "to read during research: RBI/SEBI filings", "httpfoo notes", "v1.2 notes",
                                          "Section 2.md of the rulebook")]
    check("sources (claude.ai test and review): web addresses are links (also 'www.' and upper case), 'File in our repo' "
          "only for real paths, every other note reads 'Note:', empty shows nothing",
          all(x.startswith("<a href=") for x in links) and all(x.startswith("File in our repo: ") for x in files)
          and all(x.startswith("Note: ") for x in notes) and mp.source_where("") == "" and mp.source_where(None) == "",
          str(links + files + notes))
    md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r'^\s+version:\s*"([^"]+)"', md, re.M)
    check("version: SKILL.md metadata and tf_common.SKILL_VERSION agree", m and m.group(1) == tc.SKILL_VERSION,
          f"{m.group(1) if m else None} vs {tc.SKILL_VERSION}")


def test_round5(tmpdir):
    """Fewer tool calls in Claude chat (claude.ai find-topics run, 15 Nov 2026)."""
    import brief
    import score_topics as st
    parts = brief.pack(brief.items(SKILL))
    text = "".join(t for _, t in parts)
    names = [n for n, _, _ in brief.PLAN]
    printed = [len(quiet(brief.main, ["--part", str(i)])[1]) for i in range(1, len(parts) + 1)]
    check("brief (round 5): the Chat references come in at most 5 parts, each printed part at most 26,000 "
          "characters, and every planned file is in them, with the saturation verdict rules and the outlier channels",
          len(parts) <= 5 and max(printed) <= brief.LIMIT and all(f"references/{n}" in text for n in names)
          and "## 1. The 5 verdicts" in text and "## 5. Whose comments we read" in text, str(printed))
    nl = chr(10)
    big = brief.pack([("big.md", "# Big" + nl + "## 1. One long section" + nl + ("x" * 90 + nl) * 400)], limit=10000)
    check("brief (round 5): a section longer than a part is cut at line breaks, so no part goes over the limit",
          len(big) >= 4 and all(len(t) <= 10000 for _, t in big), str([len(t) for _, t in big]))
    check("brief (round 5): the rubric's worked example and the Shorts ids are left out; the Shorts titles and the "
          "DO NOT PITCH list stay", "## 10. Worked example" not in text and "QAaR5Ul_7F4" not in text
          and "Why Brands Change Your Clothing Size" in text and "DO NOT PITCH" in text, "")
    rc_b, out_b = quiet(brief.main, ["--part", "1"])
    rc_x, out_x = quiet(brief.main, ["--part", "99"])
    check("brief (round 5): part 1 names how many parts there are and the next command; a part that does not exist "
          "exits 2", rc_b == 0 and f"part 1 of {len(parts)}" in out_b and "--part 2" in out_b and rc_x == 2, out_b[:200])
    rc, txt = quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(Path(tmpdir) / "pg"),
                              "--page", "--scorer-offsets", str(SKILL / "model" / "scorer_offsets.json")])
    pg = Path(tmpdir) / "pg" / "nukeit_topic_finder" / "2026-11-14_topics.html"
    pages = list((Path(tmpdir) / "pg").rglob("*_topics.html"))
    check("page (round 5): score_topics.py --page scores, builds the page and names the files to present in one step",
          rc == 0 and pages and "present these together, in one step" in txt and "prediction_log.csv" in txt,
          txt[-300:] + f" | pages {pages} {pg}")
    dj = example()
    dj["candidates"][0]["value"]["viewer_gets"] = "How an NBFC gold loan adds to the bill"
    fj = Path(tmpdir) / "warn_candidates.json"
    fj.write_text(json.dumps(dj, ensure_ascii=False), encoding="utf-8")
    rc_j, txt_j = quiet(st.main, [str(fj), "--out-dir", str(Path(tmpdir) / "pgw"), "--no-log", "--page"])
    check("page (round 5): with a plain-words WARN on a card, --page says to fix it and does not say to present yet",
          rc_j == 0 and "WARN plain words" in txt_j and "do not present the page yet" in txt_j
          and "present these together" not in txt_j, txt_j[-300:])


def test_round6(tmpdir):
    """Official APIs for Reddit and our own Instagram (15 Nov 2026), tested offline with fake answers."""
    import api_listen as al

    class FakeF:
        def __init__(self, routes):
            self.routes, self.blocked, self.calls = routes, {}, []

        @staticmethod
        def host(url):
            return url.split("/")[2] if "://" in url else url

        def get(self, url, ttl_hours=6.0, headers=None, cache_key=None):
            self.calls.append((url, dict(headers or {}), cache_key))
            for part, (status, body) in self.routes.items():
                if part in url:
                    return {"ok": status == 200, "status": status, "text": json.dumps(body),
                            "error": None if status == 200 else f"HTTP {status}"}
            return {"ok": False, "status": 404, "text": "", "error": "HTTP 404"}

    listing = {"data": {"children": [{"data": {"id": "p1", "title": "Rice prices in Chennai", "score": 120,
                                                "num_comments": 30, "created_utc": 1794700000,
                                                "permalink": "/r/Chennai/comments/p1/rice/"}}]}}
    comments = [{}, {"data": {"children": [
        {"data": {"body": "Please make a video on why rice costs so much", "score": 40}},
        {"data": {"body": "Visit https://spam.example for loans", "score": 1}},
        {"data": {"body": "Please make a video on why rice costs so much", "score": 2}}]}}]
    F = FakeF({"/top?": (200, listing), "/comments/p1": (200, comments)})
    r = al.reddit_listen(F, ["Chennai"], None, 5, 10, token_fn=lambda: ("TOKEN-XYZ", "ok"))
    dump = json.dumps(r)
    check("api (round 6): Reddit API posts and top comments are read; the real-viewer filter drops the link and the "
          "copy; the 'make a video' ask is found; the token never reaches the result or a cache key",
          r["subreddits"]["Chennai"][0]["title"] == "Rice prices in Chennai" and r["summary"]["n_comments_read"] == 1
          and r["summary"]["requests"] and "TOKEN-XYZ" not in dump
          and all("TOKEN-XYZ" not in (c[2] or "") and "TOKEN-XYZ" not in c[0] for c in F.calls)
          and all(c[1].get("Authorization") == "bearer TOKEN-XYZ" for c in F.calls) and r["status"].startswith("read: 1 posts"),
          r["status"])
    noisy = [{}, {"data": {"children": [
        {"kind": "t1", "data": {"body": "[deleted]", "score": 50}},
        {"kind": "t1", "data": {"body": "[removed]", "score": 40}},
        {"kind": "t1", "data": {"body": "Read the rules first", "score": 30, "author": "AutoModerator", "stickied": True}},
        {"kind": "more", "data": {"count": 12}},
        {"kind": "t1", "data": {"body": "Rice in Madurai is cheaper, why?", "score": "7"}}]}}]
    Fn = FakeF({"/top?": (200, listing), "/comments/p1": (200, noisy)})
    rn = al.reddit_listen(Fn, ["Chennai"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    Fp = FakeF({"/top?": (200, listing), "/comments/p1": (429, {})})
    rp = al.reddit_listen(Fp, ["Chennai"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    check("api (round 6, review): deleted, removed and AutoModerator comments are left out (a text score is read); "
          "a post read before a 429 on its comments is kept", rn["summary"]["n_comments_read"] == 1
          and rn["summary"]["top5"][0]["likes"] == 7 and len(rp["subreddits"]["Chennai"]) == 1
          and "stopped at HTTP 429" in rp["status"], rn["status"] + " | " + rp["status"])
    F2 = FakeF({"/top?": (429, {})})
    r2 = al.reddit_listen(F2, ["Chennai", "TamilNadu"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    check("api (round 6): Reddit API stops at the first HTTP 429 and says so", len(F2.calls) == 1
          and "stopped at HTTP 429" in r2["status"], r2["status"])
    keep = {k: os.environ.pop(k) for k in ("REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET", "IG_ACCESS_TOKEN", "IG_USER_ID",
                                           "IG_API_HOST", "IG_GRAPH_VERSION") if k in os.environ}
    try:
        F3 = FakeF({})
        r3 = al.reddit_listen(F3, ["Chennai"], None, 5, 10)
        i3 = al.instagram_listen(F3, 5, 10)
        check("api (round 6): without keys both sources say 'skipped: no API keys set' and make no call",
              r3["status"].startswith("skipped: no API keys set") and i3["status"].startswith("skipped: no API keys set")
              and not F3.calls, r3["status"] + " | " + i3["status"])
        os.environ["IG_ACCESS_TOKEN"], os.environ["IG_USER_ID"] = "IGSECRET-1", "17841"
        F4 = FakeF({"comments?": (200, {"data": [
                        {"text": "Please make a video on gold loans", "like_count": 9, "username": "viewer1"},
                        {"text": "Thank you!", "like_count": 0, "username": "nukeit"}]}),
                    "/media?": (200, {"data": [
                        {"id": "m1", "caption": "Who profits from gold", "comments_count": 2, "permalink": "https://www.instagram.com/p/m1/"},
                        {"id": "m2", "caption": "No comments here", "comments_count": 0, "permalink": "https://www.instagram.com/p/m2/"}]}),
                    "17841?fields=username": (200, {"username": "nukeit"})})
        i4 = al.instagram_listen(F4, 5, 10)
        a4 = i4["media"][0]["analysis"]
        check("api (round 6): our own Instagram comments are read through the Graph API with the token in a header; our "
              "own reply is left out; the ask is found; a post with no comments costs no call; the token never "
              "reaches the result", i4["account"] == "nukeit" and a4["n_comments_read"] == 1
              and a4["n_dropped"]["uploader"] == 1 and a4["requests"] and len(F4.calls) == 3
              and all(c[1].get("Authorization") == "Bearer IGSECRET-1" and "IGSECRET-1" not in c[0] for c in F4.calls)
              and "IGSECRET-1" not in json.dumps(i4), i4["status"])
        del os.environ["IG_ACCESS_TOKEN"], os.environ["IG_USER_ID"]
        rc, txt = quiet(al.main, ["--out-dir", str(Path(tmpdir) / "api"), "--run-date", "2026-11-14"])
        out = json.loads((Path(tmpdir) / "api" / "2026-11-14" / "api_listening.json").read_text(encoding="utf-8"))
        check("api (round 6): api_listen.py with no keys still writes api_listening.json with 'skipped' listening lines",
              rc == 0 and "skipped" in out["listening_lines"]["reddit"] and "skipped" in out["listening_lines"]["instagram"],
              txt[-200:])
    finally:
        for k in ("IG_ACCESS_TOKEN", "IG_USER_ID"):
            os.environ.pop(k, None)
        os.environ.update(keep)


W = None


def main():
    global W
    tc.utf8_stdout()
    W = tm.load_weights()
    tmpdir = tempfile.mkdtemp(prefix="tf_selftest_")
    try:
        for fn, args in ((test_model, (W,)), (test_gates, ()), (test_timing, ()), (test_steps, ()), (test_verdict, ()),
                         (test_validation, (tmpdir,)), (test_end_to_end, (tmpdir,)), (test_retrain, (tmpdir,)),
                         (test_code, ()), (test_parsers, ()), (test_fixes, (tmpdir,)), (test_round2, (tmpdir,)),
                         (test_round3, (tmpdir,)), (test_round4, (tmpdir,)),
                         (test_round5, (tmpdir,)), (test_round6, (tmpdir,))):
            try:
                fn(*args)
            except Exception as e:  # a crash is a failed check, never a silent pass
                import traceback
                check(f"{fn.__name__} crashed", False, f"{e.__class__.__name__}: {e} | " + traceback.format_exc().splitlines()[-3])
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    fails = [r for r in RESULTS if not r[1]]
    for name, ok, detail in RESULTS:
        print(("PASS " if ok else "FAIL ") + name + ((": " + detail) if (detail and not ok) else ""))
    print(f"\nselftest: {len(RESULTS) - len(fails)} of {len(RESULTS)} checks passed" + ("" if not fails else f"; {len(fails)} FAILED"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
