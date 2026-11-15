# Step 2 of 6: the skill's code

**Done.** I wrote all 10 scripts, plus one shared helper, the model folder and the 4 assets. The self-test passes 76 of 76, every check below passes, and every smoke test ran live with output kept outside the repo. I did not write SKILL.md or references/. I ran no git command that changes anything; `git status` shows only `?? .claude/skills/nukeit-topic-finder/`. I wrote no memory notes, history entries or chat copies.

SK = `<repo>/.claude/skills/nukeit-topic-finder`

## Files created (all new)
- `SK/scripts/tf_common.py`: an extra shared helper. It finds the repo (walks up to channels/skills_registry.json), works out the output paths (Paths), and holds the polite HTTP Fetcher (timeout, cache, per-host pause and cap, stop on 429).
- `SK/scripts/tf_model.py`: the v1.2 model math (identical to tf_model_proto), all 7 steps, the verdict and order rules, the page selection, the card lines and the full candidates.json validation. Imports: json, math, datetime, sys.
- `SK/scripts/score_topics.py`: validates, scores, writes scored.json and adds rows to prediction_log.csv (a same-day rerun replaces rows; picked rows are kept).
- `SK/scripts/make_page.py`: builds the page, strips dashes and emojis, and tries a PDF.
- `SK/scripts/env_check.py`, `collect_signals.py`, `collect_comments.py`, `youtube_supply.py`, `log_tool.py`, `retrain.py`, `selftest.py`.
- `SK/model/weights.json`: weights_v1.json v1.2, unchanged, plus timing.early_signal_d2, early_signal_r3, prepeak_by_type, skill_use, type_map_prepeak and floor, plus saturation.dead_rule, order_coded and long_form_min_seconds. Each added block has a provenance line and a `skill_copy` entry with the source's sha256.
- `SK/model/retrain_reference.csv`: copied from model/data, as step 1 asked.
- `SK/model/history/.gitkeep` and `SK/model/history/README.md`.
- `SK/assets/page_template.html`, `candidates_example.json`, `prediction_log_template.csv` (header only, 69 columns) and `sample_table_data.csv` (first line marks it SAMPLE; 16 long videos, 4 Shorts, a Total row).

## Checks run
- **selftest.py: 76 of 76 PASS.** It covers:
  - the model self-check: max difference 7.1e-15; IPL and Pepsi above NEET, RTE and Jana Nayagan; NEET fails G2; Who Runs India recorded as a known miss;
  - a policy topic fails G2 and drops at Step 2;
  - a trend at 10% of its peak on day 2 gets SKIP NEWS ANGLE with a 14-day lead;
  - the verdict, order, page-limit and score-band rules;
  - the bundled example end to end offline (no dashes or emojis, sources at the end, at most 3 cards, "No topic for today" when nothing passes);
  - the log dedupe;
  - the retrain paths;
  - 3.11 syntax, standard-library imports only, no emails, keys or control characters.
- **3.11 syntax:** `ast.parse(feature_version=(3,11))` OK on all 11 scripts. `research/fstring311_check.py *.py` exits 0. They also compile with warnings as errors.
- **retrain.py --check: PASSED.** With zero change, pure Python reproduces the shipped quantiles, tail tables, calibration table and NukeIt centre. Shifting the stored scores matches a full recentring (max difference 1.7e-16).
- **retrain on the SAMPLE file** (`tests/retrain_test`):
  - 5 rows take the fewer-than-12 path;
  - 13 rows run the full fit (lambda 10,000) and are rejected by the 5% rule.
  - The widen factor from our 15 reference videos alone reproduces 1.39 exactly.
- **env_check.py:** MODE=CODE_LIVE, all 3 probes OK. It warns that TF_CONTACT is not set.
- **collect_signals.py (live):**
  - Trends IN and IN-TN: 2 calls.
  - News: 4 calls (3 feeds and the Tamil gold search).
  - Wikipedia: 1 call (IPL article: peak 2 days ago, today 57% of peak).
  - Reddit: r/Chennai OK; r/TamilNadu gave a **429 at a 10 s gap**, and the code stopped Reddit as designed. I raised the Reddit pause to 20 s.
- **collect_comments.py (live, cap 2):** 2 NukeIt videos, 60 comments each, author names dropped. The Instagram plan path prints the cost and the question to ask; it never runs anything paid. A regex bug found here is fixed.
- **youtube_supply.py (live, 2 requests):** "gold jewellery wastage tamil" came out HOT (22 Tamil long videos; this year 23 with a median of 30,038 views and 3 over 1 lakh; angle overlap 0.36). The example uses these real numbers.
- **score_topics + make_page on the example:** T1 and T2 GO, T3 MAYBE (crowded, same angle), T4 dropped at Step 2 (stock tips), T5 dropped at Step 4 (2 weak steps: timing SKIP and crowded).
- **Phone check in a browser at 375x812:**
  - The example is 1.94 phone screens before the sources.
  - A worst-case test page (3 long cards, 4 Shorts, 3 drops) is 2.95; it was 3.5 before I compacted the layout.
  - No sideways scroll, and dark mode works.
- **PDF:** no Python or Node Playwright on this PC, so it falls back to "print to PDF" as designed.

Test outputs are in `<work folder>/tests/`:
- `smoke/` (signals, comments, supply);
- `example_run/` (scored.json, the page, the log, stress.html);
- the `*_output.txt` logs;
- `build/` (the one-off builders for weights.json and the example).

## Choices step 3 needs to document (JUDGMENT unless noted)
1. **The numbers for scoring_rubric.md** are in `tf_model.RULES`:
   - P 55+ passes, 40 to 54 is weak, under 40 drops;
   - demand level 1+ passes;
   - sit test 14 of 21 for a long video;
   - a long video needs 3+ values including V1 or V2;
   - timing: GO NEWS at 60%+, HOOK ONLY from 20%;
   - an outlier counts at 2x+ within 365 days; 3x is "strong";
   - the page shows 3 long cards and 4 Shorts.
   - Verdict: GO when every step passes; MAYBE when nothing fails and exactly one step is weak; dropped at the first failed step, or at the second weak step.
   - Order: GO first, then P, then demand level, then S2's centred value.
2. **Auto-reject is split.** "Foreign or unknown subject without a wallet stake", "pure tech" and "repeat without a new angle" sit in Step 1. Politics, policy debates and forecasts sit in G2.
3. **Route mapping.** The page uses R1 Tamil Nadu, R2 India to Tamil and R3 World to Tamil. For the model, R3 with `wallet_stake: true` is passed as R2, because the blind rubric's R3 means "no Indian stake".
4. **Timing.**
   - The main method is lookup_spot_day at the publish horizon: p7 if we publish within 7 days, else p14. k rounds down.
   - Rising topics use the rising-by-type table. A dated event still ahead gives GO NEWS; one already past gives SKIP NEWS ANGLE.
   - An unmeasured or small trend (under 2000 on Trends or 5,000 a day on Wikipedia) is capped at HOOK ONLY.
   - The day-2 table and the points rule appear only as cross-checks.
5. **Demand level.**
   - 3 = outlier plus 2 ask kinds; 2 = outlier plus 1 ask kind, or 2 ask kinds; 1 = either alone.
   - Ask kinds: audience_theme, fresh_comments, reddit, instagram_comments, trends. news_volume does not count.
   - If Claude's level is higher than the evidence supports, the scorer refuses it.
6. **Saturation.** A DEAD rule (I, a first guess) is added to the weights. If a topic's numbers give a different verdict from the one Claude wrote, the scorer refuses it.
7. **Page text limits:**
   - why-points: 90 characters each, at least one inline [S..] cite (cards cite inline; the full source list per idea sits in Details);
   - curiosity, viewer value and careful lines: 110 characters each;
   - script scope: 110 characters.
   - For a MAYBE, its reason is added to the "Careful" line.
8. **Retrain.**
   - The current model is compared with a free intercept, so only the slopes are judged.
   - The widen factor comes from the 15 reference videos plus logged ones, and only once 5 or more are logged.
   - In the repo it writes the skill's model/weights.json and moves the old file to model/history/. In Chat it writes weights_<date>.json.
9. **Schema.** candidates.json uses `nukeit-topic-finder/candidates v1`. The full field list is in `tf_model._validate_one` and `_validate_timing`; `assets/candidates_example.json` is the reference for candidates_schema.md.

## Still open
- Step 3: write SKILL.md and references/, including candidates_schema.md, scoring_rubric.md, model_card.md and retrain_guide.md (matching the retrain block), and update 05 section 4.6.
- evals/evals.json (05 section 4.10) was not in this task.
- The lead's repo changes: the .gitignore line for `channels/nukeit/research/topic_finder/cache/`, the registry and build changes, and git.
- Not tested:
  - a real Python 3.11 run;
  - the YouTube Data API path (no key);
  - PDF output (no Playwright on this PC);
  - Reddit at the new 20 s gap.
- TF_CONTACT is unset; the user sets a team contact. The past_videos_snapshot.md and do_not_pitch.md references do not exist yet, so env_check reports their age as null.
- Example data:
  - the example's timing curve inputs are made up and marked `measured: false`;
  - 4 of its primary sources are site homepages (BIS, BSE, CBIC, SEBI), not specific documents;
  - the page carries an EXAMPLE banner.
