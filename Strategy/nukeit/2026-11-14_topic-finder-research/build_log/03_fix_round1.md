FIX ROUND 1 REPORT (15 Nov 2026). I ran no git command that changes anything (git status only). I made no history entries, memory notes or chat copies.

Paths below use the task's names. SK = <repo>/.claude/skills/nukeit-topic-finder. R = .../scratchpad/repo. F1 = .../scratchpad/topic_finder/tests/fix1.

ISSUES

HIGH
1. Routes line false: FIXED. A new tf_model.route_counts gives each route its shown, GO, MAYBE, hidden GO, hidden MAYBE and dropped counts. make_page.routes_line now prints for Job A only. It says "nothing today" only when no idea on that route passed. Today's page reads: "Tamil Nadu: 1 shown, 2 MAYBE below the page limit; India to Tamil: 2 shown, 1 GO and 1 MAYBE below the page limit; World to Tamil: nothing today (...)".
2. A7 wipes signals: FIXED. collect_signals.merge_signals runs when a second call has the same run date. Sources fetched in that call replace their own sections. The others stay. Wikipedia curves add up and logs append.

MEDIUM
3. P scale not calibrated: (a) and (c) FIXED, (b) tooling only.
   - (a) SKILL.md A10 now says: score the drivers blind first (title and angle only).
   - (b) New scripts/calibrate_scorer.py plus model/anchor_calibration.csv (45 anchors). score_topics.py has --scorer-offsets. Offsets now reach P, Step 7 and the views model. The log has new columns p_score_raw and scorer_offsets.
   - (c) "Top fifth for us" is gone from the page. P is now "a rough guide", and its test result is described as coming from blind title scores. Same caveat in model_card.md section 3 and scoring_rubric.md section 8.
   - NOT done: the calibration run itself. It needs a scorer that has never seen the anchor CSV. I opened the file to build the tool, so I am not blind.
4. "Still hot" line: FIXED.
   - It now says how many trends "still had a tenth of their peak interest", and "a quarter" where the table has it.
   - A floor-capped call reads: "Partly. ... but this trend is small (Wikipedia peak 1,275 a day, under 5,000), so the news is only our hook."
   - Day 15 gets "Rough: day 15 is outside our tables" and a Details note.
   - Deviation: I wrote "rough", not the review's "upper bound". At day 7 with 50% or more of the peak, 20 of 20 trends were still above a tenth (n 20). A trend still at 51% on day 15 is probably stickier, not less sticky, so "upper bound" may point the wrong way.
   - The page footer now defines "still wanted".
5. Film peg past: FIXED. A past release with peg_type film is now read with the film table, counted from the release day. Scheduled and yearly pegs keep the hard SKIP. GTA 6 (19 Nov release, publish 28 Nov) gives GO NEWS, about 9 in 10. timing_rules.md rule 2 is updated.
6. Instagram cost: FIXED. capped_plan cuts the plan to fit the cap. The default is now --reels 4. It prints: "4 reels x 50 comments, about 0.46 USD at 2.30 USD per 1,000. Shall we run it?" It also tells Claude to set the actor's result limit and maximum charge. SKILL.md, signal_recipes.md and eval 9 are updated.
7. Supply pollution: FIXED.
   - ENGLISH_CHANNELS list (JUDGMENT) and is_tamil_supply.
   - Tamil-script aliases in --entity, with a note when none is given.
   - top_tamil is built from the on-topic list.
   - lang=en extractor arg, and the cache records lang. Old cache rows are refetched only on a live run.
   - Not verified: whether lang=en really changes yt-dlp search titles. The channel list does the real filtering.
   - Today's supply was recounted offline from the same cached rows (no YouTube calls), with Tamil aliases added to queries.json. Tata changed from HOT to OPEN GAP: 3 on-topic Tamil long videos once Business Casual, Think School, NDTV Profit and Business Today are left out. Bank changed from 5 to 4 videos, TVS from 28 to 26. Other verdicts are unchanged.
8. Midnight crossing: FIXED. Run date comes from --run-date on every Paths-based script (collect_signals, collect_comments, youtube_supply, score_topics, make_page), else TF_RUN_DATE, else today. env_check prints the run date. score_topics and make_page also fall back to the newest run folder of the last 2 days. SKILL.md A1 and section 7 are updated.
9. No route mix: FIXED. select_for_page swaps the third card when all 3 long cards share one route. Today the bank card went to "Also checked" ("GO, swapped out for route mix") and A2B is card 3. scoring_rubric.md section 2 documents it.
10. Theatre and Tata facts: FIXED.
    - Theatre curiosity point now reads "Ticket ₹298, and each viewer spends ₹153 on snacks. Which one really keeps the theatre alive?"
    - I checked the absolute numbers using S18 (Q2: ticket ₹298, snacks ₹153 a head, film hire 44.5%) and S17 (Q1 filing: raw food cost 21.2%). Per viewer, tickets leave about ₹165 after film hire. Snacks leave about ₹121 after raw cost. So "food pays, not films" is false in rupees. It is true only per rupee: snacks keep about ₹78 of ₹100, tickets about ₹56.
    - So I also changed the title to "Why Your Theatre Loves Your Popcorn More Than Your Ticket | In Tamil", plus D1, the scope line ("flip: snacks keep ₹78 in ₹100") and viewer_gets (it no longer says "tickets alone do not pay").
    - I did not open the Q2 FY27 filing itself.
    - Tata title now reads "...Charity Trusts Own 66% of Tata Sons | In Tamil", and D6 says Tata Sons.
    - SKILL.md A12 now adds the check that each number's wording matches the source's definition.
11. Reddit fallback: process FIXED (SKILL.md A4, signal_recipes.md, candidates_schema.md). Today's run was not re-searched, because the issue is incomplete research, not wrong research. Today's listening line now says "1 of 4 feeds read". It wrongly said "2 of 4 not read" before.
12. Chat vs Code: FIXED.
    - saturation_check.md: fewer than 5 visible YouTube results means NOT CHECKED, never OPEN GAP.
    - timing_call holds rising or past-peak calls with measured false at HOOK ONLY in both directions. Dated pegs are not held. A new timing_rules.md rule 9 covers this.
    - Card face shows "Rough: web search only".
    - In the example file, T1 and T5 are now marked measured true (made-up values, as if from a Wikipedia curve). This keeps the selftest anchor and the NO_CODE worked example valid.

LOW
13. Plain words: FIXED.
    - "Why it will work" is now a bullet list.
    - "Story strength N of 21" replaces "Sit test".
    - "N turns" is now "N chapters" in today's data and in plain_words.md.
    - The centred score and table row codes sit in one "For the analyst" line.
    - M2 is now "Trend timing study (research report 03)".
    - Link text is short ("Google News link" or the site name). Repo files show "File in our repo:".
14. Day-2 cross-check: FIXED (day-2 table and points rule shown only up to day 3).
15. Fetcher: FIXED (a connection error stops that host after 1 call).
16. Snapshot age: FIXED (date read from line 1).
17. Comments: FIXED.
    - Newest uploads first (60 days when the list has dates).
    - Round-robin across channels, so Mr.Tamilan is inside the 12-video cap.
    - Half of each video's comments by newest sort.
    - THEME_EXCLUDE filters forex and stock chatter.
    - Not run live this round.
18. Chat logs: FIXED (log_tool.py --import; SKILL.md A14, retrain_guide.md, model_card.md).
19. Smaller gaps: FIXED.
    - youtube_supply.py --outlier (2 requests from the daily cap; not run live).
    - Eval 3 now accepts Step 1 or Step 2 G2.
    - retrain.py prints "WARNING: SAMPLE file".
    - The "No topic for today" reason is built from the most common drop step.
    - The full build_snapshots.py path is in SKILL.md.
20. Six other skills fail upload rules: NOT FIXED (outside this skill; your call).
- Step-4 items #13 to #19 are covered above. #15 (Reddit 429 at 20 s) is handled by the fallback.

PAGE LENGTH: my changes pushed the page to 3.36 phone screens. I compacted it:
- Page-limit ideas share one "Below the page limit" line.
- Titles in "Also checked" drop the "| In Tamil" tag.
- The listening line shows read, partly read or skipped, and opens to the full notes.
- Listening lines are now capped at 110 characters, and the validator enforces it.
Result: sources start at 2.98 screens (390x844, headless Chrome). There is little room left.

FILES CHANGED
- SK/SKILL.md
- SK/scripts/: tf_common.py, tf_model.py, make_page.py, score_topics.py, collect_signals.py, collect_comments.py, youtube_supply.py, env_check.py, log_tool.py, retrain.py, selftest.py
- SK/references/: timing_rules.md, saturation_check.md, signal_recipes.md, scoring_rubric.md, model_card.md, retrain_guide.md, plain_words.md, candidates_schema.md
- SK/evals/evals.json
- SK/assets/: page_template.html, candidates_example.json, prediction_log_template.csv
- SK/references/past_videos_snapshot.md and do_not_pitch.md (rebuilt, dated 2026-11-15)

FILES CREATED
- SK/scripts/calibrate_scorer.py
- SK/model/anchor_calibration.csv

REPO RUN FILES
- R/channels/nukeit/research/topic_finder/2026-11-14/: candidates.json (fixes plus a fix_notes field), queries.json (aliases), supply.json, scored.json
- R/channels/nukeit/research/topic_finder/prediction_log.csv (rows for 14 Nov replaced)
- R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html

BUILD OUTPUTS
- R/deliverables/channel_skills_master_2026-11-05.zip
- Other skills' snapshots and BRAIN files rebuilt by build_snapshots.py

SCRATCH (F1)
- progress.txt and the patch scripts
- *_before backups of the changed run files and scripts
- score_out.txt, selftest_out.txt, build_*_out.txt, validate_out.txt
- measure/, page_390_fix1.png, page_1280_fix1.png

CHECKS
- selftest.py: 106 of 106 passed, exit 0 (up from 76; new checks cover every fix).
- Python 3.11: ast.parse with feature_version (3, 11) passes for all 12 scripts. fstring311_check exits 0 with no findings.
- validate_skills.py nukeit-topic-finder: OK (one warning: the description is 1,006 characters). The full run still shows the 6 old errors in other skills.
- build_snapshots.py: exit 0.
- build_zip.py: exit 0, 343 files. The inner claude_ai_upload/nukeit-topic-finder.zip holds 36 files, byte-identical to disk, with no __pycache__.
- Rescore: score_topics --run-date 2026-11-14 exits 0.
  - GO: Tata (P 80), theatre (P 77), bank (P 75), A2B (P 70).
  - MAYBE: tea, TVS, recharge.
  - Dropped: gold (Step 1), GTA (Step 2 G1), Nvidia (Step 1).
- make_page: exit 0, and the page is reproducible byte for byte. Cards are Tata, theatre and A2B (3 cards, 2 routes).
- Style scan: 0 dashes and 0 emojis on the page and in the skill text (one emoji sits in weights.json data, which I did not touch). "sure" appears only in "never sure".
- I looked at the 390 px and 1280 px screenshots.

STILL OPEN
- Calibration run (needs a fresh blind scorer).
- Today's drivers were not re-scored blind, so P stays inflated. The page caveat covers it.
- Reddit fallback for today was not run.
- No live run of the new comment selection, newest-sort reads, lang=en or --outlier.
- Not tested, as before: real claude.ai upload, a real Python 3.11, --pdf, Job E and log follow-ups, Apify, dark mode.
- The 3-screen margin is thin.
- The review's "partly" ask on international comment channels and share data is not an issue item, so it is not addressed.