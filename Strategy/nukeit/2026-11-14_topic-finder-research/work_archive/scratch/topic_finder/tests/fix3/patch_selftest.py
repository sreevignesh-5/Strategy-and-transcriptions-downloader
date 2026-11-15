import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/selftest.py"

patch(P, '''    check("timing (round 2): a near-normal curve (1.88x, peak 1,275 a day) quotes no table: HOOK ONLY, 'too small', treated as timeless",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly. Too small") and "2x usual" in r10["plain"]''',
'''    check("timing (round 2): a near-normal curve (1.88x, peak 1,275 a day) quotes no table: HOOK ONLY, 'the news is small', told as timeless",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly. The news is small") and "2x usual" in r10["plain"]''', "r10")
patch(P, '''    check("example: T1 and T2 GO, T3 MAYBE, T4 dropped at Step 2, T5 dropped at Step 4",
          v["T1"][0] == "GO" and v["T2"][0] == "GO" and v["T3"][0] == "MAYBE" and v["T4"][:2] == ("DROP", 2)''',
'''    check("example: T1 GO, T2 MAYBE at Step 2 (no primary source read yet), T3 MAYBE, T4 dropped at Step 2, T5 at Step 4",
          v["T1"][0] == "GO" and v["T2"][:2] == ("MAYBE", 2) and v["T3"][0] == "MAYBE" and v["T4"][:2] == ("DROP", 2)''', "example verdicts")
patch(P, '''  checks      candidates.json errors are caught''',
'''  round 3     review round 3: a GO needs a primary source we have read (a bare homepage, a 'to read during research'
              note or read false makes it MAYBE), the curve's peak date for the before-the-news guard, the 'news hook'
              label for too-small curves, plain gate reasons on the page, the timing source's wording
  checks      candidates.json errors are caught''', "doc round3")
patch(P, '''

W = None
''', '''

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
          and "no primary source read yet" in capped["SY"]["steps"][1]["gates"]["G3_data"], capped["SY"]["card"]["careful"])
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


W = None
''', "test_round3")
patch(P, '''(test_fixes, (tmpdir,)), (test_round2, (tmpdir,))):''',
         '''(test_fixes, (tmpdir,)), (test_round2, (tmpdir,)),
                         (test_round3, (tmpdir,))):''', "main list")
print("selftest done")
