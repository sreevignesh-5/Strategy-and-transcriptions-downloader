import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
REF = SK + "/references/"

# ---------------- timing_rules.md
F = REF + "timing_rules.md"
patch(F, '''5. **Past the peak:** the lookup table (section 5), with k rounded down to 1, 2, 3, 5 or 7. Past day 7 the code reads the day-7 row and marks the chance "rough: outside our tables" (the tables stop at day 7; we do not know if the true chance is higher or lower).''',
'''5. **Past the peak:** the lookup table (section 5), with k rounded down to 1, 2, 3, 5 or 7. Past day 7 the code reads the day-7 row and the Details box marks the chance "rough: outside our tables" (the tables stop at day 7; we do not know if the true chance is higher or lower). The card face stays short.''', "rule 5")
patch(F, '''7. **Floor:** a trend must be big enough: Google Trends traffic 2000+ or a Wikipedia peak of 5,000+ views a day. Under the floor, or not measured, it can be at most HOOK ONLY, and the card names the floor ("this trend is small (Wikipedia peak 1,275 a day, under 5,000)").''',
'''7. **Floor and size (review round 2, JUDGMENT):** the tables were learned on spikes of 5,000+ Wikipedia views a day. A curve under the floor (Google Trends under 2,000, or a Wikipedia peak under 5,000 a day) or with a peak under 3x its normal level (`peak_over_baseline` under 3: normal interest alone is already above a tenth of the peak, so "still wanted" would be true by default) is **not read with the tables**. The call is HOOK ONLY, no table chance is quoted, and the card says "Too small to read as a trend ... so we treat it as timeless and use the news only as the hook". Details gives the numbers and the table value that was not used. A size that is not measured at all caps the call at HOOK ONLY, as before.''', "rule 7")
patch(F, '''9. **News counts are not a curve.**''', '''10. **A curve that peaked before the news** (review round 2): if a past-peak curve's peak is 3 or more days before `peg_date`, the curve does not show this news yet. The code holds the call at HOOK ONLY, quotes no table chance and says "check again in 2 days". Measure the curve again 2 days later (Job E), or set `measured: false` if you cannot.
9. **News counts are not a curve.**''', "rule 10")
patch(F, '''- "Partly. Nearly all trends like this still had a tenth of their peak interest 2 weeks later, but this trend is small (Wikipedia peak 1,275 a day, under 5,000), so the news is only our hook."''',
'''- "Partly. Too small to read as a trend: Wikipedia visits are near normal (about 2x usual at the peak), so we treat it as timeless and use the news only as the hook." (rule 7)
- "Partly. Our curve ends before this news, so it cannot show the new interest yet; we use the news only as the hook and check again in 2 days." (rule 10)''', "plain examples")
patch(F, '''- **Claude Code (CODE_LIVE):** `collect_signals.py --wiki en:Article_title` fetches 45 days of Wikipedia views and prints peak, days since peak, today's share, day-2 share, climb days and peak over baseline. Copy them into the timing fields, with `measured: true` and `wiki_peak_views` = the peak.''',
'''- **Claude Code (CODE_LIVE):** `collect_signals.py --wiki en:Article_title` fetches 45 days of Wikipedia views and prints peak, days since peak, today's share, day-2 share, climb days and peak over baseline. Copy them into the timing fields, with `measured: true`, `wiki_peak_views` = the peak and `peak_over_baseline` (always copy it: rule 7 needs it). Check the peak date against `peg_date` (rule 10).''', "measure")

# ---------------- saturation_check.md
F = REF + "saturation_check.md"
patch(F, '''| OPEN GAP | relevance search: 3 or fewer on-topic Tamil long videos | Go. The strongest case (check English or Hindi proof of demand) |''',
'''| OPEN GAP | 3 or fewer on-topic Tamil long videos in the relevance search **and** 3 or fewer in the "this year" search | Go. The strongest case (check English or Hindi proof of demand) |''', "open gap row")
patch(F, '''**How Step 4 scores it:** OPEN GAP passes.''', '''JUDGMENT (review round 2, 15 Nov 2026): OPEN GAP now needs both searches. Before, it looked at the relevance search alone, so a topic with 2 Tamil videos over 1 lakh this year (Tata, 14 Nov run) was shown as an "open gap". Now such a topic falls through to SATURATED, HOT or CROWDED.

**How Step 4 scores it:** OPEN GAP passes.''', "open gap note")

# ---------------- plain_words.md
F = REF + "plain_words.md"
patch(F, '''| algorithm (as a cause) | "YouTube shows it to people who stayed and liked similar videos" |''',
'''| algorithm (as a cause) | "YouTube shows it to people who stayed and liked similar videos" |
| MCA filings, filed numbers | "company filings", "numbers from company reports" |
| TIDCO | "the Tamil Nadu government's company" |
| TN, TN's | "Tamil Nadu", "Tamil Nadu's" |
| NBFC | "loan company" |
| ATP, SPH | "average ticket", "snack spend per viewer" |
| YoY, CAGR, EBITDA | "on a year", "growth a year", "profit before some costs" |
| floor, baseline, table row, day 15 is outside our tables | keep these in Details; the card says "too small to read as a trend" or nothing |

`make_page.py` prints a `WARN plain words` line when one of these sits on a card face (outside Details and Sources). Rewrite that line in `candidates.json` and score again. (Review round 2, 15 Nov 2026.)''', "jargon swaps")
