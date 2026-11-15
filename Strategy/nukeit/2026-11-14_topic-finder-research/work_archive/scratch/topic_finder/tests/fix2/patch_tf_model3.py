import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"
patch(F, """        return (f"Too small to read as a trend: only about {_exact(wk)} people a day looked it up on Wikipedia, "
                f"and our tables need {_exact(floor['wiki_peak_min'])}")""",
"""        return (f"Too small to read as a trend: only about {_exact(wk)} Wikipedia visits a day at the peak, "
                f"and our tables need {_exact(floor['wiki_peak_min'])}")""", "visits")
# saturation: OPEN GAP needs both searches
patch(F, """    if rel["n_tamil"] <= v["OPEN GAP"]["n_tamil_max"]:
        return "OPEN GAP\"""", """    if rel["n_tamil"] <= v["OPEN GAP"]["n_tamil_max"] and yr["n_tamil"] <= RULES["open_gap_max_this_year"]:
        # review round 2 (JUDGMENT): both searches must show 3 or fewer Tamil long videos; a topic with 2 Tamil
        # videos over 1 lakh this year is not an open gap even if the relevance search shows few
        return "OPEN GAP\"""", "open gap both")
# model sources: real repo path, and each table's own test result
patch(F, """         "publisher": "NukeIt topic finder, views model", "date": "2026-11-14", "file": "model/weights.json"},
        {"id": "M2", "title": ("Trend timing study: 223 random India Wikipedia spikes, Apr to Oct 2026; on later months, "
                               "the day-2 share put a lasting trend above a fading one about 84 times in 100"),
         "publisher": "Trend timing study (research report 03)", "date": "2026-11-14", "file": "model/weights.json (timing)"},""",
"""         "publisher": "NukeIt topic finder, views model", "date": "2026-11-14", "file": SKILL_FILE_PREFIX + "model/weights.json"},
        {"id": "M2", "title": ("Trend timing study: 223 random India Wikipedia spikes of 5,000+ views a day, Apr to Oct 2026. "
                               "Tested on later months: the day-2 table (right about 84 times in 100) and a type-only table "
                               "(75 in 100). The other tables were not tested that way; each card's Details names the "
                               "table it used"),
         "publisher": "Trend timing study (research report 03)", "date": "2026-11-14",
         "file": SKILL_FILE_PREFIX + "model/weights.json (timing block)"},""", "model sources")
patch(F, """def model_sources(weights):""", """SKILL_FILE_PREFIX = ".claude/skills/nukeit-topic-finder/"   # where this skill's files sit in our repo


def model_sources(weights):""", "prefix const")
# run(): formats asked and the Shorts summary
patch(F, """    n_now = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown)
    return {""", """    n_now = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown)
    shorts_checked = [t for t in ordered if t["format"] == "short" or t["format_asked"] == "short"]
    return {""", "shorts checked")
patch(F, """            "scorer_offsets": scorer_offsets or None,
            "routes": routes,""", """            "scorer_offsets": scorer_offsets or None, "formats": doc.get("formats", "both"),
            "shorts_checked": len(shorts_checked),
            "shorts_dropped": sum(1 for t in shorts_checked if t["verdict"] == "DROP"),
            "routes": routes,""", "run formats")
# validation: optional formats key
patch(F, """    if "lead_days" in doc and not _is_int(doc["lead_days"], 1, 60):""", """    if "formats" in doc and doc["formats"] not in FORMATS_ASKED:
        E.append(f"formats must be one of {list(FORMATS_ASKED)} (what the user asked for; default both)")
    if "lead_days" in doc and not _is_int(doc["lead_days"], 1, 60):""", "validate formats")
