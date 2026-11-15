"""Self-test for nukeit-topic-finder. Offline: no network calls. Run it after any change to the scripts or weights.

  python selftest.py            prints PASS or FAIL for each check and exits 1 if any check fails

What it checks:
  model       weights match train.py (selfcheck rows), the 05 anchors as revised in v1.2 (IPL and Pepsi above NEET,
              RTE and Jana Nayagan with gates applied; Who Runs India recorded as a known miss), NEET fails G2,
              bad calls refused, unknown keys warned, why lines, low-ceiling path gives Low
  gates       a policy topic with no money system fails G2; with a money system it passes; forecasts and stock tips fail
  timing      a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE (14-day lead); rising films, scheduled dates,
              the size floor
  steps       saturation verdicts from numbers, demand levels, value and scope routing, score bands
  verdict     GO / MAYBE / dropped rules, the order (GO, MAYBE, then P, demand, model), the page limits
  checks      candidates.json errors are caught (missing driver, inflated demand, missing cite, certainty words,
              saturation verdict that does not match its numbers)
  end to end  the bundled example scores and renders offline: 2 GO, 1 MAYBE, 2 dropped, all 3 routes, one Short;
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


# ------------------------------------------------------------------ steps
def test_steps():
    S = W["saturation"]
    def blk(n, med, mx, k):
        return {"n_tamil": n, "median_views_tamil": med, "max_views_tamil": mx, "n_tamil_100k": k}
    check("saturation: 3 Tamil videos is an OPEN GAP", tm.saturation_verdict(blk(3, 5000, 9000, 0), blk(1, 0, 0, 0), W) == "OPEN GAP")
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
    T = lambda i, v, p, d, cz, f="long": {"id": i, "title": i, "verdict": v, "p_score": p, "demand_level": d, "s2_centred": cz,  # noqa: E731
                                          "format": f, "decided_at": None, "reason": ""}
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
    check("example: T1 and T2 GO, T3 MAYBE, T4 dropped at Step 2, T5 dropped at Step 4",
          v["T1"][0] == "GO" and v["T2"][0] == "GO" and v["T3"][0] == "MAYBE" and v["T4"][:2] == ("DROP", 2)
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
    check("retrain: 5 logged videos on the SAMPLE file take the fewer-than-12 path (coefficients unchanged, usual views updated)",
          rc == 0 and "Fewer than 12" in txt and new["long"]["coefficients"] == W["long"]["coefficients"]
          and new["channel_medians_views_column"] == "Engaged views", txt[-300:])
    write_log(13, out / "log13.csv")
    rc, txt = quiet(rt.main, ["--studio", str(sample), "--log", str(out / "log13.csv"), "--today", "2026-11-14",
                              "--out-dir", str(out / "o13"), "--dry-run"])
    check("retrain: 13 logged videos run the full fit (lambda chosen by leave-one-out, 5% rule applied)",
          rc == 0 and "Lambda" in txt and ("Not accepted" in txt or "Anchors" in txt), txt[-400:])


# ------------------------------------------------------------------ code rules
ALLOWED = {"argparse", "ast", "copy", "csv", "datetime", "email", "hashlib", "html", "importlib", "io", "json", "math",
           "os", "platform", "random", "re", "shutil", "statistics", "subprocess", "sys", "tempfile", "time", "tokenize", "traceback",
           "urllib", "xml", "pathlib", "contextlib", "tf_common", "tf_model", "score_topics", "make_page", "log_tool",
           "retrain", "collect_signals", "collect_comments", "youtube_supply", "env_check"}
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


W = None


def main():
    global W
    tc.utf8_stdout()
    W = tm.load_weights()
    tmpdir = tempfile.mkdtemp(prefix="tf_selftest_")
    try:
        for fn, args in ((test_model, (W,)), (test_gates, ()), (test_timing, ()), (test_steps, ()), (test_verdict, ()),
                         (test_validation, (tmpdir,)), (test_end_to_end, (tmpdir,)), (test_retrain, (tmpdir,)),
                         (test_code, ()), (test_parsers, ())):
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
