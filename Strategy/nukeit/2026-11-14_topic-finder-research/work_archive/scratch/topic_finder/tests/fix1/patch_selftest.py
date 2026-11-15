"""Patch selftest.py for review round 1: new checks for every fix."""
from pathlib import Path

p = Path(r"<repo>/.claude/skills/nukeit-topic-finder/scripts/selftest.py")
s = p.read_text(encoding="utf-8")


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)


rep('''  timing      a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE (14-day lead); rising films, scheduled dates,
              the size floor''', '''  timing      a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE (14-day lead); rising films, scheduled dates,
              the size floor; a film released before publish day is not SKIP; news-count curves are held at HOOK
              ONLY; the floor and day-15 lines; no day-2 cross-check after day 3''')
rep('''  verdict     GO / MAYBE / dropped rules, the order (GO, MAYBE, then P, demand, model), the page limits''',
    '''  verdict     GO / MAYBE / dropped rules, the order (GO, MAYBE, then P, demand, model), the page limits, the
              route-mix swap and the routes line (a Tamil Nadu GO cut by the limit is not "nothing today")
  fixes       review round 1: signals merge (A7 keeps A3), run date (TF_RUN_DATE), a refused connection stops a
              host, Instagram capped plan, Tamil supply filters, snapshot date, Chat log import, scorer offsets''')

# timing: new checks
rep('''    check("timing: the plain line uses a natural frequency", "in 10" in r7["plain"] or "in 20" in r7["plain"], r7["plain"])''',
    '''    check("timing: the plain line uses a natural frequency", "in 10" in r7["plain"] or "in 20" in r7["plain"], r7["plain"])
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
                trends_traffic=None, wiki_peak_views=1275)
    r10 = tm.timing_call(tata, "2026-11-14", W)
    check("timing: under the size floor the line says Partly and names the floor (no 'nearly all ... still wanted' contradiction)",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly.") and "1,275" in r10["plain"]
          and "5,000" in r10["plain"] and "still wanted" not in r10["plain"], r10["plain"])
    check("timing: day 15 after the peak is flagged as outside the tables, and no day-2 or points cross-check after day 3",
          "outside our tables" in r10["plain"] and any("outside our tables" in n for n in r10["notes"])
          and not r10["cross_checks"], r10["plain"])
    r11 = tm.timing_call(dict(base, peg_type="business", days_since_peak=3, share_of_peak_today=0.4), "2026-11-14", W)
    check("timing: past the peak, the card gives both a tenth and a quarter of the peak",
          "a tenth of their peak interest" in r11["plain"] and "a quarter" in r11["plain"], r11["plain"])''')

# verdict: T helper gets a route; route mix and routes line
rep('''    T = lambda i, v, p, d, cz, f="long": {"id": i, "title": i, "verdict": v, "p_score": p, "demand_level": d, "s2_centred": cz,  # noqa: E731
                                          "format": f, "decided_at": None, "reason": ""}''',
    '''    T = lambda i, v, p, d, cz, f="long", r="R2": {"id": i, "title": i, "verdict": v, "p_score": p, "demand_level": d,  # noqa: E731
                                                  "s2_centred": cz, "format": f, "decided_at": None, "reason": "",
                                                  "route": r, "route_name": tm.PAGE_ROUTE[r], "kind": "TIMELESS"}''')
rep('''    many = [T(f"g{i}", "GO", 80 - i, 2, 0.0) for i in range(5)] + [T(f"s{i}", "GO", 70 - i, 2, 0.0, "short") for i in range(6)]
    _, page = tm.select_for_page(many)
    check("page: at most 3 long cards and 4 Shorts; the rest go to Also checked with 'Page limit'",
          len(page["cards"]) == 3 and len(page["shorts"]) == 4
          and sum(1 for x in page["also_checked"] if x["step"] == "Page limit") == 4)''',
    '''    many = [T(f"g{i}", "GO", 80 - i, 2, 0.0) for i in range(5)] + [T(f"s{i}", "GO", 70 - i, 2, 0.0, "short") for i in range(6)]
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
          "Tamil Nadu 1 shown, plus 1 MAYBE below the page limit" in line and "India to Tamil 2 shown, plus 1 GO" in line
          and "World to Tamil: nothing today (no Tamil wallet stake)" in line, line)
    nosw = [T("a", "GO", 80, 1, 0.0), T("b", "GO", 79, 1, 0.0), T("c", "GO", 78, 1, 0.0, r="R1"), T("d", "GO", 70, 1, 0.0, r="R1")]
    o2, p2 = tm.select_for_page(nosw)
    l2 = mp.routes_line({"job": "A", "routes": tm.route_counts(o2, p2, {})})
    check("page: a route whose only GO was cut reads 'below the page limit', not 'nothing today'; no swap when routes mix",
          p2["cards"] == ["a", "b", "c"] and "Tamil Nadu 1 shown, plus 1 GO below the page limit" in l2
          and p2["route_mix_swap"] is None, l2)
    check("page: Job B and other single-topic pages print no routes line", mp.routes_line({"job": "B", "routes": sc["routes"]}) == "")''')

# end to end: page checks for plain words, P caveat, footer, sources
rep('''    check("page: light and dark colour tokens, phone width", "prefers-color-scheme: dark" in page and "width=device-width" in page)''',
    '''    check("page: light and dark colour tokens, phone width", "prefers-color-scheme: dark" in page and "width=device-width" in page)
    check("page: P is a rough guide, with no 'Top fifth for us' claim (scores were not blind)",
          "Top fifth for us" not in page and "rough guide" in page and "blind scores of titles alone" in page)
    check("page: plain words: 'Story strength', reasons as a list, no centred score or table codes outside the analyst line",
          "Story strength" in page and "Sit test" not in page and '<div class="ln"><b>Why it will work</b><ul>' in page
          and "agent 3" not in page and page.count("centred score") == page.count("For the analyst"), "")
    check("page: the footer says what 'still wanted' means, and Chat-style rough inputs carry a marker on the card",
          "Still wanted" in page and "Rough: web search only" in page)
    gn = mp.link_text("https://news.google.com/rss/articles/CBMiwAFBVV95cUxQ?oc=5")
    check("page: long Google News links show short text", gn == "Google News link" and mp.link_text("https://www.bseindia.com/x") == "bseindia.com")''')
rep('''    check("page: 'No topic for today' with the next dated peg when nothing passes",
          "No topic for today" in pg2 and "IPL 2027 mini-auction" in pg2 and '<article class="card"' not in pg2)''',
    '''    check("page: 'No topic for today' with the next dated peg when nothing passes",
          "No topic for today" in pg2 and "IPL 2027 mini-auction" in pg2 and '<article class="card"' not in pg2)
    check("page: the 'No topic for today' reason names the step where most ideas stopped",
          "stopped at Step 2 Gates" in pg2, re.sub(r"<[^>]+>", " ", pg2)[:0])''')

# retrain: SAMPLE warning
rep('''    check("retrain: 5 logged videos on the SAMPLE file take the fewer-than-12 path (coefficients unchanged, usual views updated)",
          rc == 0 and "Fewer than 12" in txt''', '''    check("retrain: the SAMPLE Studio file is flagged with a WARNING", "WARNING: SAMPLE file" in txt, txt[:200])
    check("retrain: 5 logged videos on the SAMPLE file take the fewer-than-12 path (coefficients unchanged, usual views updated)",
          rc == 0 and "Fewer than 12" in txt''')

# new fixes test block
rep('''W = None


def main():''', '''def test_fixes(tmpdir):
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
    tc.write_json(run / "signals.json", {"run_date": "2026-11-14", "trends": {"IN": [{"title": "gold rate"}]},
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
          ok_env and tc.newest_run_file(nxt, "signals.json") == run / "signals.json")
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
    (sk / "references" / "past_videos_snapshot.md").write_text("# NukeIt past videos snapshot (2026-10-01)\\n", encoding="utf-8")
    (sk / "references" / "do_not_pitch.md").write_text("# no date here\\n", encoding="utf-8")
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


W = None


def main():''')
rep('''                         (test_code, ()), (test_parsers, ())):''', '''                         (test_code, ()), (test_parsers, ()), (test_fixes, (tmpdir,))):''')
rep('''           "retrain", "collect_signals", "collect_comments", "youtube_supply", "env_check"}''',
    '''           "retrain", "collect_signals", "collect_comments", "youtube_supply", "env_check", "calibrate_scorer"}''')
p.write_text(s, encoding="utf-8")
print("patched selftest.py")
