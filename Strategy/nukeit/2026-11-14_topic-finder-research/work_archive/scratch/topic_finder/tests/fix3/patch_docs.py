import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
REF = SK + "/references/"

# collect_signals: say to copy peak_date
patch(SK + "/scripts/collect_signals.py",
      '''            "note": "Wikipedia user views; use status, days_since_peak, share_of_peak_today, day2_share, rise_days, "
                    "peak_over_baseline and peak_views (as wiki_peak_views) in candidates.json timing"}''',
      '''            "note": "Wikipedia user views; use status, peak_date, days_since_peak, share_of_peak_today, day2_share, "
                    "rise_days, peak_over_baseline and peak_views (as wiki_peak_views) in candidates.json timing "
                    "(days_since_peak counts from last_date, the day before the run)"}''', "signals note")

# timing_rules.md
T = REF + "timing_rules.md"
patch(T, '''The call is HOOK ONLY, no table chance is quoted, and the card says "Too small to read as a trend ... so we treat it as timeless and use the news only as the hook".''',
      '''The call is HOOK ONLY, no table chance is quoted, and the card says "The news is small ... so we tell it as a timeless story and use the news only as the opening"; its label reads "TIMELESS, news hook (publish by <date>)" and the top line counts it as timeless (review round 3).''', "rule 7")
patch(T, '''10. **A curve that peaked before the news** (review round 2): if a past-peak curve's peak is 3 or more days before `peg_date`, the curve does not show this news yet.''',
      '''10. **A curve that peaked before the news** (review round 2): if a past-peak curve's peak is 3 or more days before `peg_date`, the curve does not show this news yet. The code uses the curve's own `peak_date` (copy it from `collect_signals.py`); without it, it counts back from the curve's last day, the day before the run (review round 3).''', "rule 10")
patch(T, '''Copy them into the timing fields, with `measured: true`,''', '''Copy them into the timing fields (with `peak_date`), with `measured: true`,''', "copy peak_date")
patch(T, '''- "Partly. Too small to read as a trend: Wikipedia visits are near normal (about 2x usual at the peak), so we treat it as timeless and use the news only as the hook." (rule 7)''',
      '''- "Partly. The news is small (Wikipedia visits only about 2x usual), so we tell it as a timeless story and use the news only as the opening." (rule 7)''', "example line")

# model_card.md
M = REF + "model_card.md"
patch(M, "On the newest videos it ranked ideas worse than a coin (46 in 100 pairs).",
      "On the newest videos it ranked ideas no better than a coin (46 in 100 pairs).", "coin 1")
patch(M, "on the newest 173 videos, P ranked ideas worse than a coin:", "on the newest 173 videos, P ranked ideas no better than a coin:", "coin 2")
patch(M, "- P's newer-video results are worse than a coin (section 3);", "- P's newer-video results are no better than a coin (section 3);", "coin 3")
patch(M, '''From the timing tables, or "Too small to read as a trend ... the news is just our hook" when the curve is too small or near normal (section 2).''',
      '''From the timing tables, or "The news is small ... so we tell it as a timeless story and use the news only as the opening" when the curve is too small or near normal (section 2); that card's label is "TIMELESS, news hook".''', "still hot")

# scoring_rubric.md
SR = REF + "scoring_rubric.md"
patch(SR, '''| G3 data | the core numbers cannot be checked against primary sources, or no primary source is listed |''',
      '''| G3 data | the core numbers cannot be checked against primary sources, or no primary source is listed. Cap (review round 3): if no listed primary source has been read yet (its url is a bare homepage, its title says "to read during research" or "not found", or `read` is false), the gate passes but the idea is MAYBE at most, with the reason on the card |''', "G3 row")
patch(SR, '''| 2 Gates | G1 fit, G2 safety, G3 data, G4 format router (section 5) | all 4 pass | (none) | any of G1, G2, G3 fails (G4 only routes to a Short) |''',
      '''| 2 Gates | G1 fit, G2 safety, G3 data, G4 format router (section 5) | all 4 pass | (none; no primary source read yet caps it at MAYBE) | any of G1, G2, G3 fails (G4 only routes to a Short) |''', "steps row")

# candidates_schema.md
CS = REF + "candidates_schema.md"
patch(CS, '''Each: `id` (unique, like `"S1"`; ids starting with `M` are kept for the model), `title`, `date` (YYYY-MM-DD), and `url` (http or https) or `file`; `publisher` optional |''',
      '''Each: `id` (unique, like `"S1"`; ids starting with `M` are kept for the model), `title`, `date` (YYYY-MM-DD), and `url` (http or https) or `file`; `publisher` optional; `read` optional (true/false; set `false` on a source we have not read yet) |''', "sources row")
patch(CS, '''| `data` | `core_numbers_checkable` true/false; `primary_source_ids` (a list of ids from `sources`); `why` |''',
      '''| `data` | `core_numbers_checkable` true/false; `primary_source_ids` (a list of ids from `sources`); `why`. A primary source counts for GO only once we have read it: give its exact page (not a bare homepage) and never a title like "to read during research" or "not found"; if none is read, the idea is MAYBE at most (G3 cap). For a private company's deal with no filing, the companies' joint statement counts (say so in `careful`) |''', "data row")
patch(CS, '''- Optional: `day2_share` (0 to 1), `rise_days`, `trends_traffic`, `wiki_peak_views` (whole numbers),''',
      '''- Optional: `peak_date` (YYYY-MM-DD, the curve's peak day; copy it from `collect_signals.py`), `day2_share` (0 to 1), `rise_days`, `trends_traffic`, `wiki_peak_views` (whole numbers),''', "peak_date opt")

# plain_words.md
PW = REF + "plain_words.md"
patch(PW, '''| NBFC | "loan company" |''', '''| NBFC | "loan company" |
| wallet stake, D2 self-relevance | "money link to Tamil viewers", "not about our viewers' own money or life" (the page drops gate codes like "G1 fit") |''', "plain swap")
patch(PW, '''| floor, baseline, table row, day 15 is outside our tables | keep these in Details; the card says "too small to read as a trend" or nothing |''',
      '''| floor, baseline, table row, day 15 is outside our tables | keep these in Details; the card says "the news is small" or nothing |''', "floor row")

# audience_themes.md: real viewers
AT = REF + "audience_themes.md"
patch(AT, '''## Share counts (review round 2, 15 Nov 2026)''',
      '''## Real viewers (review round 3, 15 Nov 2026)

`collect_comments.py` counts only comments that look like real viewers. Before the themes are counted it leaves out the channel's own comments, exact copies of a comment (spam is often pasted many times), and comments with links, phone numbers or "join my channel" style promotion (`filtered_out` in `comments.json` says how many). Account age is not public through yt-dlp, so likes from other viewers stand in for "real, long-term YouTube users": each theme's `weight` is its comments plus its likes divided by 10, and themes are ranked by it. On the 14 Nov run, 5 of 992 comments were left out (all the channels' own pinned link posts).

## Share counts (review round 2, 15 Nov 2026)''', "real viewers")

# SKILL.md
SKM = SK + "/SKILL.md"
patch(SKM, '''10. **Each GO pick's headline number gets 3 independent checks** before the page is shown (carried over from nukeit-research mode A).''',
      '''10. **Each GO pick's headline number gets 3 independent checks** before the page is shown (carried over from nukeit-research mode A). A GO needs a primary source we have read; with none read, the code makes the idea MAYBE.''', "rule 10")
patch(SKM, '''Copy the stats into `timing`: `status`, `days_since_peak`,''', '''Copy the stats into `timing`: `status`, `peak_date`, `days_since_peak`,''', "A7 peak_date")
patch(SKM, '''If they disagree, fix the number or the words, or drop the pick. Add the sources and run A11 again if anything changed.''',
      '''If they disagree, fix the number or the words, or drop the pick. A primary counts only once read: cite its exact page (never a bare homepage), and never list it as "to read during research" or "not found"; if no primary is read, the code makes the pick MAYBE. For a private company's deal with no filing, the companies' joint statement counts; say so in Careful. Add the sources and run A11 again if anything changed.''', "A12")
patch(SKM, '''Each: topic name; labels GO or MAYBE, NOW ("publish by <date>") or TIMELESS, route,''',
      '''Each: topic name; labels GO or MAYBE, NOW ("publish by <date>"), TIMELESS, or "TIMELESS, news hook" (a news curve too small to be a trend), route,''', "labels")
patch(SKM, '''- `scripts/selftest.py`: 119 offline checks (run after any change).''', '''- `scripts/selftest.py`: 130 offline checks (run after any change).''', "selftest count")
patch(SKM, '''- Share counts are not public (only YouTube Studio has them);''',
      '''- Only real viewers count: the script leaves out the channel's own comments, exact copies, links, phone numbers and promotion, and ranks themes by comments plus likes ([audience_themes.md](references/audience_themes.md)).
- Share counts are not public (only YouTube Studio has them);''', "A4 real viewers")
print("docs done")
