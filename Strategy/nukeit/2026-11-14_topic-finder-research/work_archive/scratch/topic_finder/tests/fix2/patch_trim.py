import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"
patch(F, '''    if near_normal:
        return f"Too small to read as a trend: Wikipedia visits are near normal (about {max(1, round(pob))}x usual at the peak)"
    if wk is not None:
        return (f"Too small to read as a trend: only about {_exact(wk)} Wikipedia visits a day at the peak, "
                f"and our tables need {_exact(floor['wiki_peak_min'])}")
    return (f"Too small to read as a trend: only about {_exact(tr)} Google searches, and our tables need "
            f"{_exact(floor['trends_traffic_min'])}")''',
'''    if near_normal:
        return f"Too small to read as a trend (Wikipedia visits only about {max(1, round(pob))}x usual), so it is timeless"
    if wk is not None:
        return (f"Too small to read as a trend ({_exact(wk)} Wikipedia visits a day at the peak; our tables need "
                f"{_exact(floor['wiki_peak_min'])}), so it is timeless")
    return (f"Too small to read as a trend (about {_exact(tr)} Google searches; our tables need "
            f"{_exact(floor['trends_traffic_min'])}), so it is timeless")''', "short small words")
patch(F, '''        plain = ("Partly. " + _small_words(t, floor, floor_ok, pob, near_normal)
                 + ", so we treat it as timeless and use the news only as the hook")''',
'''        plain = "Partly. " + _small_words(t, floor, floor_ok, pob, near_normal) + "; the news is just our hook"''', "short plain")
patch(F, '''        plain = ("Partly. Our curve ends before this news, so it cannot show the new interest yet; we use the news only "
                 "as the hook and check again in 2 days")''',
'''        plain = ("Partly. Our curve ends before this news, so it cannot show the new interest yet; the news is just our "
                 "hook, and we check again in 2 days")''', "short before-peg")
# page: the Shorts status joins the top line; the Also checked page-limit reasons get shorter
F = SK + "/scripts/make_page.py"
patch(F, '''    elif (cards and scored.get("job") == "A" and scored.get("formats", "both") != "long"):
        out.append(f'<p class="meta">{clean(shorts_none_line(scored))}</p>')''', '''''', "remove separate shorts line")
patch(F, '''    d = tm.date_words(scored["run_date"], True)
    return (", ".join(parts) + ". " + (", ".join(mix) + ". " if mix else "")
            + f'Checked {d}. Model {scored["model_version"]}.')''',
'''    d = tm.date_words(scored["run_date"], True)
    shorts_none = (shorts_none_line(scored) + " ") if (not scored["page"]["shorts"] and scored.get("job") == "A"
                                                        and scored.get("formats", "both") != "long") else ""
    return (", ".join(parts) + ". " + (", ".join(mix) + ". " if mix else "") + shorts_none
            + f'Checked {d}. Model {scored["model_version"]}.')''', "shorts in top line")
patch(F, '''    if not n:
        return "Shorts: none today (no Short idea was checked in this run)."
    return f"Shorts: none today (the {_plural(n, 'Short idea')} we checked did not pass; see Also checked)."''',
'''    if not n:
        return "No Shorts today (none was checked)."
    return f"No Shorts today ({n} checked, none passed)."''', "shorter shorts words")
patch(F, '''            f'<b>{clean(short_title(a["title"]))}</b> ({clean(a.get("short") or a["reason"])})' for a in lim) + ".</li>")''',
'''            f'<b>{clean(short_title(a["title"]))}</b> ({clean(_short_limit(a))})' for a in lim) + ".</li>")''', "also short")
patch(F, '''def link_text(url):''', '''def _short_limit(a):
    """'MAYBE, weak at Step 4 Saturation' becomes 'MAYBE, Step 4' (page length; the full reason is in scored.json)."""
    s = a.get("short") or a["reason"]
    return re.sub(r"weak at (Step \d+)\b[^,;)]*", r"\1", s)


def link_text(url):''', "short limit fn")
# tf_model: count a Short as checked only when asked as a Short, or routed and past Steps 1 and 2
F = SK + "/scripts/tf_model.py"
patch(F, '''    shorts_checked = [t for t in ordered if t["format"] == "short" or t["format_asked"] == "short"]''',
'''    shorts_checked = [t for t in ordered if t["format_asked"] == "short"
                      or (t["format"] == "short" and t.get("decided_at_step") not in (1, 2))]''', "shorts checked rule")
