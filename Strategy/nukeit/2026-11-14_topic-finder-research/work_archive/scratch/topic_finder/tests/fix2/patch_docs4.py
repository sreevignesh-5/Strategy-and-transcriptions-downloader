import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
REF = SK + "/references/"
F = REF + "candidates_schema.md"
patch(F, '''| `lead_days` | optional whole number 1 to 60 (default 14): days from today to publish |''',
'''| `lead_days` | optional whole number 1 to 60 (default 14): days from today to publish |
| `formats` | optional: what the user asked for, `both` (default), `long` or `short`. With `both` and no Short on the page, the top line says "No Shorts today" and why |''', "formats row")
patch(F, '''- Optional: `day2_share` (0 to 1), `rise_days`, `trends_traffic`, `wiki_peak_views` (whole numbers), `peak_over_baseline` (above 0), `wiki_article` (`"en:Article_title"`, used by `log_tool.py --followup`). Extra text such as `signal` is ignored.''',
'''- Optional: `day2_share` (0 to 1), `rise_days`, `trends_traffic`, `wiki_peak_views` (whole numbers), `peak_over_baseline` (above 0), `wiki_article` (`"en:Article_title"`, used by `log_tool.py --followup`). Extra text such as `signal` is ignored. Always give `wiki_peak_views` and `peak_over_baseline` when you have a curve: a curve under 5,000 a day or under 3x its normal level is too small to read with the tables ([timing_rules.md](timing_rules.md) rule 7), and a past-peak curve whose peak is 3+ days before `peg_date` is held at HOOK ONLY (rule 10).''', "timing optional")
F = REF + "retrain_guide.md"
patch(F, '''2. **Features:** the same 38 (D1 to D12, the 7 flags, pillar, route, veins, 3 gate flags), rebuilt from the pick-time scores in the log.''',
'''2. **Features:** the same 38 (D1 to D12, the 7 flags, pillar, route, veins, 3 gate flags), rebuilt from the pick-time scores in the log. If a row was scored with scorer offsets, the log keeps them as JSON in `scorer_offsets` and the retrain applies the same offsets to that row, so every row sits on one scale (review round 2). An old row that says only "yes" is read on Claude's raw scale, and the report says so.''', "features")
