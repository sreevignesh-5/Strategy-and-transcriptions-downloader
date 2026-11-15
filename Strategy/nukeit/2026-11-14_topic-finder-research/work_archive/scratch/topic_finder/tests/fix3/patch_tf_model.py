import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/tf_model.py"

# 1 header docstring
patch(P, "fan war, defamation risk, faith or tragedy risk), G3 data (core numbers checkable, 1+ primary source),\n",
      "fan war, defamation risk, faith or tragedy risk), G3 data (core numbers checkable, 1+ primary source;\n"
      "                   a GO needs one primary source we have read: an exact page, not a bare homepage or a\n"
      "                   'to read during research' note; else the idea is MAYBE at most, review round 3),\n", "header G3")
patch(P, "                   Indian or Tamil wallet stake, not pure tech,", "                   money link to Indian or Tamil viewers, not pure tech,", "header step1")
patch(P, "route R3 needs a wallet stake),", "route R3 needs a money link to Indian or Tamil viewers),", "header G1")
patch(P, "  Verdict          GO: every step passes. MAYBE: no step fails and exactly one is weak. Dropped: a step fails, or two\n"
         "                   or more are weak (the second weak step is where it dropped).\n",
      "  Verdict          GO: every step passes. MAYBE: no step fails and exactly one is weak, or every step passes but no\n"
      "                   primary source has been read yet (G3 cap). Dropped: a step fails, or two or more are weak (the\n"
      "                   second weak step is where it dropped).\n", "header verdict")
# 2 import
patch(P, "import datetime\nimport json\nimport math\nimport sys\n", "import datetime\nimport json\nimport math\nimport sys\nfrom urllib.parse import urlparse\n", "import urlparse")
# 3 fit wording
patch(P, '        bad.append("a foreign or unknown subject with no Indian or Tamil wallet stake")',
         '        bad.append("a foreign or unknown subject with no money link to Indian or Tamil viewers")', "fit wording")
# 4 gate_step
patch(P, 'def gate_step(c, fmt_asked):\n    """Step 2: G1 to G4. Returns the step dict plus the format after the G4 router."""',
      'UNREAD_MARKS = ("to read during research", "not read yet", "not found")\n\n\n'
      'def source_unread(s):\n'
      '    """True when a source cannot count as read (review round 3): `read` is false, its title says it is still to be\n'
      '    read or was not found, or its url is a bare homepage (no page path). A primary source counts only once read."""\n'
      '    if not isinstance(s, dict):\n'
      '        return True\n'
      '    if s.get("read") is False:\n'
      '        return True\n'
      '    title = str(s.get("title", "")).lower()\n'
      '    if any(m in title for m in UNREAD_MARKS):\n'
      '        return True\n'
      '    url = s.get("url")\n'
      '    if isinstance(url, str) and url.startswith(("http://", "https://")) and not s.get("file"):\n'
      '        u = urlparse(url)\n'
      '        if u.path in ("", "/") and not u.query:\n'
      '            return True\n'
      '    return False\n\n\n'
      'def gate_step(c, fmt_asked, sources=None):\n'
      '    """Step 2: G1 to G4. Returns the step dict plus the format after the G4 router.\n\n'
      '    sources (optional, id -> source): when given, G3 also checks that at least one primary source was read. If\n'
      '    none was, the gate still passes but the step carries a cap: the idea can be MAYBE at most (SKILL.md rule 10:\n'
      '    a GO pick needs a read primary source before the page is shown)."""', "gate_step sig")
patch(P, '        g1_bad.append(f"D2 self-relevance is {s[\'D2\']} (needs 2)")',
         '        g1_bad.append(f"not about our viewers\' own money or life (scored {s[\'D2\']} of 3, needs 2)")', "G1 D2 words")
patch(P, '        g1_bad.append(f"D4 hidden system is {s[\'D4\']} (needs {g1_need_d4} for a {\'long video\' if fmt == \'long\' else \'Short\'})")',
         '        g1_bad.append(f"too little hidden money system to explain (scored {s[\'D4\']} of 3, needs {g1_need_d4} for a "\n'
         '                      f"{\'long video\' if fmt == \'long\' else \'Short\'})")', "G1 D4 words")
patch(P, '        g1_bad.append("a world story with no Indian or Tamil wallet stake")',
         '        g1_bad.append("a world story with no money link to Indian or Tamil viewers")', "G1 R3 words")
patch(P, '''    elif not data["primary_source_ids"]:
        g3_bad.append("no primary source listed for the core numbers")
    res = {"G1_fit": "fail" if g1_bad else "pass", "G2_safety": "fail" if g2_bad else "pass",
           "G3_data": "fail" if g3_bad else "pass",''',
'''    elif not data["primary_source_ids"]:
        g3_bad.append("no primary source listed for the core numbers")
    unread = []
    if sources is not None and not g3_bad:
        unread = [i for i in data["primary_source_ids"] if source_unread(sources.get(i))]
    cap = bool(unread) and len(unread) == len(data["primary_source_ids"])
    res = {"G1_fit": "fail" if g1_bad else "pass", "G2_safety": "fail" if g2_bad else "pass",
           "G3_data": "fail" if g3_bad else ("pass, but no primary source read yet (MAYBE at most)" if cap else "pass"),''', "G3 unread")
patch(P, '''            "reason": bad[0] if bad else ("all 4 gates pass" + ("; G4 says it fits a Short" if routed else "")),
            "label": "JUDGMENT (scores) and EVIDENCE (G3 sources)"}
    return step, fmt, routed''',
'''            "reason": bad[0] if bad else ("all 4 gates pass" + ("; G4 says it fits a Short" if routed else "")
                                          + (f"; G3: no primary source read yet ({', '.join(unread)}), so MAYBE at most"
                                             if cap else "")),
            "label": "JUDGMENT (scores) and EVIDENCE (G3 sources)"}
    if cap and not bad:
        step["cap"] = "MAYBE"
        step["cap_short"] = ("we have not read a primary source for its numbers yet (a filing, regulator or official "
                             "page); we read it before we call it GO")
    return step, fmt, routed''', "G3 cap")
# 5 verdict
patch(P, '''    if weak:
        return "MAYBE", weak[0]["step"], weak[0].get("short") or weak[0]["reason"]
    return "GO", None, ""''',
'''    if weak:
        return "MAYBE", weak[0]["step"], weak[0].get("short") or weak[0]["reason"]
    capped = next((s for s in sorted(steps, key=lambda s: s["step"]) if s.get("cap") == "MAYBE"), None)
    if capped is not None:   # review round 3: a GO needs a primary source we have read
        return "MAYBE", capped["step"], capped.get("cap_short") or capped["reason"]
    return "GO", None, ""''', "verdict cap")
patch(P, '    """GO: all pass. MAYBE: no fail and exactly one weak. DROP: a fail (first one) or a second weak step."""',
         '    """GO: all pass. MAYBE: no fail and exactly one weak, or all pass with a MAYBE cap (G3: no primary source read yet).\n'
         '    DROP: a fail (first one) or a second weak step."""', "verdict doc")
# 6 evaluate_topic
patch(P, 'def evaluate_topic(c, run_date, weights, usual_long=None, usual_short=None, scorer_offsets=None):',
         'def evaluate_topic(c, run_date, weights, usual_long=None, usual_short=None, scorer_offsets=None, sources=None):', "eval sig")
patch(P, '''    Claude's whole-number scores."""
    steps = [fit_step(c)]
    g, fmt, routed_g4 = gate_step(c, c["format"])''',
'''    Claude's whole-number scores. sources (optional, id -> source) lets G3 check that a primary source was read."""
    steps = [fit_step(c)]
    g, fmt, routed_g4 = gate_step(c, c["format"], sources)''', "eval gate call")
# 7 run
patch(P, '''    topics = [evaluate_topic(c, run_date, weights, usual_long, usual_short, scorer_offsets) for c in doc["candidates"]]''',
'''    src = {s["id"]: s for s in doc.get("sources", []) if isinstance(s, dict)}
    topics = [evaluate_topic(c, run_date, weights, usual_long, usual_short, scorer_offsets, src) for c in doc["candidates"]]''', "run sources")
patch(P, '''    n_now = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown)''',
'''    n_now = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown)
    n_hook = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown and (t.get("timing") or {}).get("too_small"))''', "n_hook")
patch(P, '''"shown_now": n_now, "shown_timeless": len(shown) - n_now,''',
         '''"shown_now": n_now, "shown_timeless": len(shown) - n_now,
                        "shown_news_hook": n_hook,''', "summary hook")
# 8 small words
patch(P, '''    if near_normal:
        return f"Too small to read as a trend (Wikipedia visits only about {max(1, round(pob))}x usual), so it is timeless"
    if wk is not None:
        return (f"Too small to read as a trend ({_exact(wk)} Wikipedia visits a day at the peak; our tables need "
                f"{_exact(floor['wiki_peak_min'])}), so it is timeless")
    return (f"Too small to read as a trend (about {_exact(tr)} Google searches; our tables need "
            f"{_exact(floor['trends_traffic_min'])}), so it is timeless")''',
'''    if near_normal:
        return f"The news is small (Wikipedia visits only about {max(1, round(pob))}x usual)"
    if wk is not None:
        return (f"The news is small ({_exact(wk)} Wikipedia visits a day at the peak; a real trend has "
                f"{_exact(floor['wiki_peak_min'])}+)")
    return (f"The news is small (about {_exact(tr)} Google searches; a real trend has "
            f"{_exact(floor['trends_traffic_min'])}+)")''', "small words")
patch(P, '''        plain = "Partly. " + _small_words(t, floor, floor_ok, pob, near_normal) + "; the news is just our hook"''',
         '''        plain = ("Partly. " + _small_words(t, floor, floor_ok, pob, near_normal)
                 + ", so we tell it as a timeless story and use the news only as the opening")''', "small plain")
# 9 peak date
patch(P, '''        if status == "past_peak" and peg_date is not None and _is_number(t.get("days_since_peak")):
            peak_day = run_date - datetime.timedelta(days=int(t["days_since_peak"]))''',
'''        if status == "past_peak" and peg_date is not None and (t.get("peak_date") or _is_number(t.get("days_since_peak"))):
            # review round 3: collect_signals counts days_since_peak from the curve's last day (Wikipedia data ends the
            # day before the run), so use its peak_date when given; else run date minus 1 minus days_since_peak
            peak_day = (parse_date(t["peak_date"]) if t.get("peak_date")
                        else run_date - datetime.timedelta(days=1 + int(t["days_since_peak"])))''', "peak_date")
# 10 M2
patch(P, '"Tested on later months: the day-2 table (right about 84 times in 100) and a type-only table "\n'
         '                               "(75 in 100). The other tables',
         '"Tested on later months: the day-2 table put a lasting trend above a fading one about 84 times "\n'
         '                               "in 100, and a type-only table 75 in 100. The other tables', "M2 AUC")
# 11 validation: read flag, peak_date
patch(P, '''        url, fil = s.get("url"), s.get("file")
        if not ((isinstance(url, str) and url.startswith(("http://", "https://"))) or _is_text(fil)):
            E.append(f"{where} ({sid}) needs a url (http or https) or a file path")''',
'''        url, fil = s.get("url"), s.get("file")
        if not ((isinstance(url, str) and url.startswith(("http://", "https://"))) or _is_text(fil)):
            E.append(f"{where} ({sid}) needs a url (http or https) or a file path")
        if "read" in s and not isinstance(s["read"], bool):
            E.append(f"{where} ({sid}).read must be true or false (false: we have not read it yet)")''', "valid read")
patch(P, '''    if t.get("status") == "past_peak":
        if not _is_int(t.get("days_since_peak"), 1):''',
'''    if t.get("peak_date") is not None and not _date_ok(t.get("peak_date")):
        E.append(P + "timing.peak_date must be YYYY-MM-DD (copy peak_date from collect_signals.py)")
    if t.get("status") == "past_peak":
        if not _is_int(t.get("days_since_peak"), 1):''', "valid peak_date")
print("tf_model done")
