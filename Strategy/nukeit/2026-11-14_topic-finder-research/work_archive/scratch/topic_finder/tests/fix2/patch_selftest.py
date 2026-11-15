import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/selftest.py"
patch(F, '''    tata = dict(base, peg_type="business", days_since_peak=15, share_of_peak_today=0.51, day2_share=0.54,
                trends_traffic=None, wiki_peak_views=1275)
    r10 = tm.timing_call(tata, "2026-11-14", W)
    check("timing: under the size floor the line says Partly and names the floor (no 'nearly all ... still wanted' contradiction)",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly.") and "1,275" in r10["plain"]
          and "5,000" in r10["plain"] and "still wanted" not in r10["plain"], r10["plain"])
    check("timing: day 15 after the peak is flagged as outside the tables, and no day-2 or points cross-check after day 3",
          "outside our tables" in r10["plain"] and any("outside our tables" in n for n in r10["notes"])
          and not r10["cross_checks"], r10["plain"])''',
'''    tata = dict(base, peg_type="business", days_since_peak=15, share_of_peak_today=0.51, day2_share=0.54,
                trends_traffic=None, wiki_peak_views=1275, peak_over_baseline=1.88)
    r10 = tm.timing_call(tata, "2026-11-14", W)
    check("timing (round 2): a near-normal curve (1.88x, peak 1,275 a day) quotes no table: HOOK ONLY, 'too small', treated as timeless",
          r10["decision"] == "HOOK ONLY" and r10["plain"].startswith("Partly. Too small") and "2x usual" in r10["plain"]
          and " in 10" not in r10["plain"] and r10["p_publish"] is None and "timeless" in r10["plain"]
          and any("too small" in n for n in r10["notes"]), r10["plain"])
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
          yearly_small["decision"] == "SKIP NEWS ANGLE", yearly_small["plain"])''', "timing checks")
patch(F, '''    check("saturation: 3 Tamil videos is an OPEN GAP", tm.saturation_verdict(blk(3, 5000, 9000, 0), blk(1, 0, 0, 0), W) == "OPEN GAP")''',
'''    check("saturation: 3 Tamil videos is an OPEN GAP", tm.saturation_verdict(blk(3, 5000, 9000, 0), blk(1, 0, 0, 0), W) == "OPEN GAP")
    check("saturation (round 2): 3 in the main search but 5 this year with 2 over 1 lakh is HOT, not OPEN GAP",
          tm.saturation_verdict(blk(3, 8051, 27162, 0), blk(5, 27162, 226615, 2), W) == "HOT")''', "saturation check")
patch(F, '''    check("sources: the timing study is named as report 03, not an agent",
          all("agent" not in m["publisher"] for m in tm.model_sources(W)))''',
'''    check("sources: the timing study is named as report 03, not an agent",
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
    doc["candidates"] = [c for c in doc["candidates"] if c["format"] == "long"]
    cf = Path(tmpdir) / "r2_cands.json"
    cf.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    rc, txt = quiet(st.main, [str(cf), "--out-dir", str(out), "--no-log"])
    sc = json.loads((out / "2026-11-14" / "scored.json").read_text(encoding="utf-8"))
    page = mp.page_html(sc)
    check("page (round 2): with no Short among the ideas, Job A says 'Shorts: none today' with the reason",
          rc == 0 and "Shorts: none today (no Short idea was checked" in page, txt[-200:])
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
          r.get("from_cache") and r.get("counts") is True and r.get("age_days") == 44 and S.budget.used == 0, str(r))''', "test_round2")
patch(F, '''                         (test_code, ()), (test_parsers, ()), (test_fixes, (tmpdir,))):''',
'''                         (test_code, ()), (test_parsers, ()), (test_fixes, (tmpdir,)), (test_round2, (tmpdir,))):''', "runner")
patch(F, '''  fixes       review round 1: signals merge (A7 keeps A3), run date (TF_RUN_DATE), a refused connection stops a
              host, Instagram capped plan, Tamil supply filters, snapshot date, Chat log import, scorer offsets''',
'''  fixes       review round 1: signals merge (A7 keeps A3), run date (TF_RUN_DATE), a refused connection stops a
              host, Instagram capped plan, Tamil supply filters, snapshot date, Chat log import, scorer offsets
  round 2     review round 2: small or near-normal curves quote no table, a curve that peaked before the news is
              held, hard date rules stay, OPEN GAP needs both searches, model source paths and table test results,
              Step 7 bands marked rough without calibration, card-face jargon, the 'Shorts: none today' line, no
              local paths in scored.json, offsets in the log and in retrain, the outlier cache''', "doc")
