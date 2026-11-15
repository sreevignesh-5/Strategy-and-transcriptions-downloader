# Retrain guide (Job D): teach the model from our own videos

**In one line:** every topic we score is written to `prediction_log.csv` before we publish; once our videos are out, we export their numbers from YouTube Studio, and `scripts/retrain.py` checks how our calls did and carefully updates the model.

This follows lead decision 5 and the `retrain` block in `model/weights.json` (audit 2, 14 Nov 2026). It replaces the first plan in report 05 section 4.6 where they differ (section 9 lists why). Labels: **EVIDENCE** = tested. **JUDGMENT** = our rule.

Contents: 1 Before you start. 2 Export from YouTube Studio. 3 Run it. 4 What changes with fewer than 12 videos. 5 What changes with 12 or more. 6 Where the files go. 7 Read the report. 8 Roll back. 9 How this differs from report 05. 10 Not built yet. 11 Test it.

## 1. Before you start

- Topics are logged at pick time by `score_topics.py` (no hindsight): both scores (the views model S2 and the psychology score P), the timing call, the verdict and the views range.
- When a video goes live, mark it: `python3 scripts/log_tool.py --pick T1 --run-date 2026-11-14 --video VIDEO_ID --published 2026-11-28`. Only picked rows with a video id can train the model.
- A video needs to be **28 days old or more** before it counts.

## 2. Export from YouTube Studio (the user does this; Claude never signs in)

1. YouTube Studio, then **Insights** (the page that used to be called Analytics), then **Advanced mode** (or "See more").
2. Open the **Content** tab. Set the date range to **Lifetime**.
3. Add these metrics: **Engaged views**, Impressions, Impressions click-through rate, Average view duration, Average percentage viewed, Subscribers, Watch time.
4. Keep the Studio language on **English** so the column names match.
5. **Export current view**, then CSV. It downloads a zip with `Chart data.csv`, `Table data.csv` and `Totals.csv`. We use **`Table data.csv`**.
6. Do it once for long videos and once for Shorts (or one export of everything: the script splits by length, over 180 seconds is long). Downloads are limited to 500 rows, which is enough for us.
7. Save it: in Claude Code, in `channels/nukeit/data/studio_exports/<YYYY-MM-DD>/` (the repo is private; these files never leave it). In Claude chat, upload the CSVs to the conversation.

Columns the script reads: `Content` (the video id), `Video title`, `Video publish time`, `Duration` (seconds or H:MM:SS), `Views`, `Engaged views`. Other columns are ignored. It skips the "Total" row, lines starting with `#`, and commas in numbers.

**Why Engaged views (EVIDENCE):** on 24 Aug 2026 YouTube changed public views to count from the first frame; the old meaning is now "engaged views" (YouTube blog, 19 Aug 2026). The script uses Engaged views when every long video has them, else Views, and writes which column it used into the new file.

## 3. Run it

```
python3 scripts/retrain.py --studio "<folder>/Table data.csv" --studio "<folder>/Shorts Table data.csv" --dry-run
python3 scripts/retrain.py --studio "<folder>/Table data.csv" --studio "<folder>/Shorts Table data.csv"
```

- Always run `--dry-run` first and show the user the printed report.
- `--log FILE` uses another prediction log (default: the run folder's `prediction_log.csv`). `--weights FILE` starts from another weights file. `--today YYYY-MM-DD` is for tests.
- `python3 scripts/retrain.py --check` re-runs the recipe checks on the current file (zero change must reproduce every shipped table).

## 4. With fewer than 12 logged long videos (JUDGMENT: the guard)

The model's terms stay exactly as they are. Only these change:
- **Our usual views:** the median of our 20 most recent long uploads (the model's default), the 90-day median (shown for context), and the median of our 15 newest Shorts that are 14 days old or more.
- **The range width for NukeIt** (`nukeit_range.widen_factor`), once 5 or more logged videos exist: from the spread of our 15 labelled videos plus the logged ones around the model's middle.
- A line in `retrain_history`.

## 5. With 12 or more logged long videos

1. **Target, the same as training:** ln(views / median views of the same channel's 20 nearest long uploads, the video itself left out; the edges fill from the other side), using one views column for all rows.
2. **Features:** the same 38 (D1 to D12, the 7 flags, pillar, route, veins, 3 gate flags), rebuilt from the pick-time scores in the log. If a row was scored with scorer offsets, the log keeps them as JSON in `scorer_offsets` and the retrain applies the same offsets to that row, so every row sits on one scale (review round 2). An old row that says only "yes" is read on Claude's raw scale, and the report says so.
3. **Fit:** ridge regression pulled toward the current terms on the standardised scale; negative terms are allowed (18 of the 38 shipped terms are negative). Lambda is chosen by leave-one-out from 1, 3, 10, 30, 100, 300, 1,000, 3,000 and 10,000 (ties go to the larger lambda; the shipped value is 1,000).
4. **No term moves more than 30%** of max(its size, 0.0113) in one retrain.
5. **Accept only if all 3 hold:** the leave-one-out error is at least 5% lower than the current terms give (compared with a free intercept, so only the slopes are judged); the anchors still pass (IPL and Pepsi rank above NEET, RTE and Jana Nayagan with gates applied, and NEET still fails G2); and the self-check passes on the new file.
6. **On accept:** the old file goes to `model/history/weights_<old version>_<date>.json`, the version goes up (v1.2 to v1.3), and the centre, the centred quantiles, the tail tables and the calibration table are recomputed from `model/retrain_reference.csv` by shifting the stored scores by the change in terms. EVIDENCE: `retrain.py --check` showed that zero change reproduces the shipped tables and that a shift matches a full recentring (largest difference 1.7e-16, 14 Nov 2026).

## 6. Where the files go

| Where it runs | New weights | Report |
|---|---|---|
| Claude Code in the repo (no `--weights`, no `--out-dir`) | this skill's `model/weights.json` (the master copy); the old file is copied to `model/history/` first | `channels/nukeit/research/topic_finder/<date>/retrain_report_<date>.html` |
| Claude chat, or `--out-dir` | `weights_<date>.json` in the output folder (Chat cannot change an installed skill) | `retrain_report_<date>.html` in the same folder |

Picks scored in Claude chat live in that chat's `prediction_log.csv`. Before a retrain, download it and run `python3 scripts/log_tool.py --import <file>` in Claude Code, so those rows join the repo log (rows already there are kept).

After a retrain in Claude Code: run `scripts/selftest.py`, then rebuild the skills zip (`docs/skill_build_log/master_v2/build_snapshots.py`, then `build_zip.py`) and save to GitHub. In Chat: download `weights_<date>.json` and use `score_topics.py --weights weights_<date>.json`, or bring it to Claude Code and put it in `model/weights.json` there.

## 7. Read the report

- "Studio rows: N (L long, S Shorts). Views column used: Engaged views."
- "Logged long videos usable: N (need 12 to change the coefficients)", then one "skipped" line per logged video that could not be used (not in the export, under 28 days old, scores missing).
- "Usual views now: long X, Shorts Y."
- "Range widen factor ... was ...".
- With 12 or more: the lambda, the leave-one-out error against the current one and the % change, then "Anchors pass; self-check pass" and the 5 biggest moves, or "Not accepted".

## 8. Roll back

Copy the right file from `model/history/` over `model/weights.json`, run `python3 scripts/selftest.py`, and rebuild the zip.

## 9. How this differs from report 05 section 4.6 (and why)

| Report 05 said | We do | Why (audit 2) |
|---|---|---|
| Target: engaged views over an age-bucket median (28 to 90, 90 to 365, 365+ days) | The training target: the median of the same channel's 20 nearest uploads, video excluded | The shipped terms and every table were built on that target |
| A 13 by 13 solve | All 38 features | The model has 38 features |
| Weights stay at 0 or above | Negative terms allowed | 18 of the 38 shipped terms are negative |
| Lambda 1 to 100 on the raw scale | 1 to 10,000 on the standardised scale | The shipped lambda is 1,000 on that scale |

The 12-row guard, the 30% move cap, the 5% rule, the anchors and `model/history/` are kept from report 05.

## 10. Not built yet (honest list)

- **Settling S2 against P.** `log_tool.py --report` prints, for our picked videos, how many big hits (2x our usual at +14 days) came from P's top-fifth ideas and from S2's leans-low ideas. A change of roles (which score sorts the page) needs a rule written down **before** the retrain that uses 12 or more logged long videos (`ranking_in_skill.settle` in `model/weights.json`). The same holds for bringing back a "Medium" for leans-low ideas.
- **Shorts:** there is no Shorts model (base rates only); retrain updates only our usual Shorts views.
- **Side models** for clicks and average percentage viewed (report 05 section 4.6 item 5) are not built.
- **Timing tables** are not updated by retrain. `log_tool.py --followup` and `--report` measure them (Brier score); retune them by hand once a quarter.

## 11. Test it (made-up data)

`assets/sample_table_data.csv` is a SAMPLE Studio export (16 long videos, 4 Shorts, a Total row). `scripts/selftest.py` runs it with 5 logged rows (the fewer-than-12 path) and 13 rows (the full fit; the 5% rule rejects it). EVIDENCE (14 Nov 2026): both paths behaved as described above.
