import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"

# --- header docs
patch(F, """                   A dated event past by publish day is SKIP, except a film or show release (read with the film
                   table, because releases last). A curve estimated from news counts (measured false) is held at
                   HOOK ONLY in both directions.""",
"""                   A dated event past by publish day is SKIP, except a film or show release (read with the film
                   table, because releases last). A curve estimated from news counts (measured false) is held at
                   HOOK ONLY in both directions. A curve too small to be a trend (under the size floor, or a peak
                   under 3x its normal level) is not read with the tables: HOOK ONLY, treated as timeless. A curve
                   whose peak is 3+ days before the news peg does not show that news yet: HOOK ONLY, measure again.""",
"doc timing")
patch(F, """  Step 4 Saturation  OPEN GAP passes;""",
"""  Step 4 Saturation  OPEN GAP (3 or fewer Tamil long videos in BOTH searches) passes;""", "doc saturation")
patch(F, """  Step 7 Score     P (the 02 rubric total, 0 to 100): 55+ passes, 40 to 54 is weak, under 40 drops (02 band).""",
"""  Step 7 Score     P (the 02 rubric total, 0 to 100): 55+ passes, 40 to 54 is weak, under 40 drops (02 band). The bands
                   are on the blind labellers' scale: they hold for Claude's scores only with scorer offsets
                   (calibrate_scorer.py) and blind driver scores (SKILL.md A10).""", "doc P bands")

# --- rules
patch(F, """    "timing_hook_only": 0.20,
""", """    "timing_hook_only": 0.20,
    "timing_min_peak_over_baseline": 3.0,  # Step 3 (review round 2, JUDGMENT): a peak under 3x its normal level is
                                           # not a trend; the 03 tables were learned on spikes of 5,000+ views a day
    "timing_peak_before_peg_days": 3,      # Step 3: a curve whose peak is this many days or more before the news peg
                                           # does not show that news yet (held at HOOK ONLY; measure again in 2 days)
    "open_gap_max_this_year": 3,           # Step 4 (review round 2, JUDGMENT): OPEN GAP also needs 3 or fewer Tamil
                                           # long videos in the 'this year' search, not only the relevance search
""", "RULES")
patch(F, """FORMATS = ("long", "short")
""", """FORMATS = ("long", "short")
FORMATS_ASKED = ("both", "long", "short")
""", "FORMATS_ASKED")

# --- timing: method texts name the table's own test result
patch(F, """        method = (f"film rule: releases last; we publish {days_after} days after the release on "
                  f"{date_words(peg_date) if peg_date else 'its date'}, read with the table of {row['n']} past film and "
                  "show releases (03)")""",
"""        method = (f"film rule: releases last; we publish {days_after} days after the release on "
                  f"{date_words(peg_date) if peg_date else 'its date'}, read with the table of {row['n']} past film and "
                  "show releases (03; this table was not tested on later months)")""", "film method")
patch(F, """        method = f"table of past rising '{ptype}' trends ({row['n']} of them, 03)\"""",
"""        method = f"table of past rising '{ptype}' trends ({row['n']} of them, 03; this table was not tested on later months)\"""",
"rising method")
patch(F, """        method = (f"table of past trends: {k} days after the peak, today at {round(c * 100)}% of the peak "
                  f"({row['n']} past trends like this, 03)")""",
"""        method = (f"table of past trends: {k} days after the peak, today at {round(c * 100)}% of the peak "
                  f"({row['n']} past trends like this, 03; this table was not tested on later months)")""", "lookup method")

# --- timing: day-15 tail leaves the card face (issue: page length and jargon)
patch(F, """            notes.append(f"{k} days after the peak is outside our tables (they stop at day 7), so we read the day-7 row "
                         "and treat the chance as rough")
            card_tail = f" Rough: day {k} is outside our tables."
""", """            notes.append(f"{k} days after the peak is outside our tables (they stop at day 7), so we read the day-7 row "
                         "and treat the chance as rough")
""", "day-15 tail")
patch(F, """    notes, card_tail, analyst = [], "", \"\"""", """    notes, analyst = [], \"\"""", "notes init")

# --- timing: too small, and curve before the peg
patch(F, """    floor_capped = False
    held = False
    if decision is None:
        if p >= RULES["timing_go_news"]:
            decision = "GO NEWS"
        elif p >= RULES["timing_hook_only"]:
            decision = "HOOK ONLY"
        else:
            decision = "SKIP NEWS ANGLE"
        if decision == "GO NEWS" and floor_ok is not True:""",
"""    floor_capped = False
    held = False
    too_small = False
    before_peg = False
    p_table = p
    pob = t.get("peak_over_baseline")
    if decision is None:
        if p >= RULES["timing_go_news"]:
            decision = "GO NEWS"
        elif p >= RULES["timing_hook_only"]:
            decision = "HOOK ONLY"
        else:
            decision = "SKIP NEWS ANGLE"
        near_normal = _is_number(pob) and pob < RULES["timing_min_peak_over_baseline"]
        if status == "past_peak" and peg_date is not None and _is_number(t.get("days_since_peak")):
            peak_day = run_date - datetime.timedelta(days=int(t["days_since_peak"]))
            if (peg_date - peak_day).days >= RULES["timing_peak_before_peg_days"]:
                before_peg = True
                notes.append(f"the curve's peak ({date_words(peak_day)}) is before the news on {date_words(peg_date)}, so "
                             "the curve does not show this news yet; measure it again in 2 days (Job E)")
    if decision is not None and (floor_ok is False or near_normal) and p_table is not None:
        # Review round 2 (JUDGMENT): the 03 tables were learned on spikes of 5,000+ views a day. A small or
        # near-normal curve is not a trend, so its table chance is not quoted: we treat the topic as timeless.
        too_small = True
        decision = "HOOK ONLY"
        notes.append(_small_note(t, floor, floor_ok, pob, near_normal, p_table))
        p, p25 = None, None
        plain = "Partly. " + _small_words(t, floor, floor_ok, pob, near_normal) + \
            ", so we treat it as timeless and use the news only as the hook"
    elif decision is not None and before_peg and p_table is not None:
        decision = "HOOK ONLY"
        notes.append(f"the table chance ({in_10(p_table)}) describes the old peak, not this news, so it is not used")
        p, p25 = None, None
        plain = ("Partly. Our curve ends before this news, so it cannot show the new interest yet; we use the news only "
                 "as the hook and check again in 2 days")
    elif decision is not None and p_table is not None:
        if decision == "GO NEWS" and floor_ok is not True:""", "too small / before peg")
