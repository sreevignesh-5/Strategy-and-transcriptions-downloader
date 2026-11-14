FIX ROUND 3 REPORT (15 Nov 2026)

All 3 medium issues and the three open items from round 2 are fixed. Most low issues are fixed too. Every check passes, and selftest is now 130 of 130.

I ran no git command that changes anything (git status still lists the same 26 entries). I made no history entries, memory notes or chat copies, and started no paid service.

**Two things you need to know**
- **The web tool saved a PDF without my asking.** I called WebFetch on IRDAI's Part 1 PDF to read it. The tool returned unreadable binary and saved the file on its own in this session's tool-results folder as `webfetch-1794688794748-iad5g0.pdf` (3.1 MB). I did not open it or use it. Please confirm this is fine, or delete it.
- **I read the IRDAI paper in the browser pane.** The paper is on iib.gov.in/dr, which irdai.gov.in's "LEARN MORE" banner links to. I used read-only JavaScript to open its sections; nothing was submitted.

Paths: SK = repo/.claude/skills/nukeit-topic-finder, R = repo, F3 = scratchpad/topic_finder/tests/fix3.

**MEDIUM ISSUES**

1. **GO cards whose primary source was never read: FIXED (code, both cards, docs).**
   - **Code (my own call, not the checker's exact fix).** `tf_model.source_unread()` treats a source as unread when `read` is false, its title says "to read during research" or "not found", or its url is a bare homepage. `gate_step` (and `evaluate_topic` and `run`, which pass the source list down) caps an idea at MAYBE when none of its primary sources has been read. The card then says "MAYBE because: we have not read a primary source for its numbers yet...".
   - **Why a cap, not a drop.** The checker suggested dropping such ideas at G3. That would also have dropped today's 3 MAYBE ideas (tea, TVS, recharge), which have unread primaries too. Rule 10 only covers GO picks, so a cap enforces it without dropping them.
   - **Bank card (T3).** I found and read the IRDAI paper:
     - Section 3, para 45: "effective pay-outs on Group Credit Life have risen to around 45%". This is for loan companies, not banks.
     - Section 8, table B: the proposed cap on cover sold with a loan is 2% (single premium) to 2.5% (multi-year).
     - The paper's 28% is premium growth, not a commission, so I took 28% off the card.
     - The headline 45% now has 3 sources: IRDAI (S23, primary), PolicyCircle (S45) and Outlook Money (S22).
     - S23 is now https://iib.gov.in/dr, and I added S50 for IRDAI's own listing page. Careful line: "The 45% is at loan companies and includes rewards; the 2% to 2.5% cap is only a plan. We give no advice."
   - **A2B card (T1).** No company press release turned up. The primary is now S5, the companies' joint statement via Reuters (WebFetch confirmed the wording). Careful line: "Deal size is from the companies' joint statement (A2B is private, so no filing)...". SKILL.md A12 now says a private deal's joint statement counts.
   - Updated docs: SKILL.md rule 10, A12, scoring_rubric.md and candidates_schema.md (the optional `read` field).
   - **Example changed.** The bundled example's T2 now shows the cap (1 GO, 2 MAYBE, 2 dropped). I changed example S11 to the BIS consumer FAQ page and read it.

2. **A2B title overstated: FIXED.**
   - Title: "Murdoch's Son's Firm Now Controls A2B. Why Pay ₹1,600 Crore for Sweets? | In Tamil".
   - Curiosity point: "Why would Murdoch's son's firm pay ₹1,600 crore to control a Chennai sweet shop?" It is shorter than the checker's wording, because of page length.
   - "19x ... in under 2 days" is fixed in both places, and [S5][S6] are cited for the ₹1,600 crore.

3. **Scratchpad paths in the dossier: FIXED.** I replaced 26 paths in the 10 files. Files that exist in the dossier now point there (`kit/train.py`, `../data/nukeit_longform_decode_2026-11-14.csv`); the rest read `<work folder>/...`. The README explains `<work folder>`. A grep for the user folder, AppData or the session id finds nothing in the dossier, skill, run files or page. Both audit JSON files still parse.

**LOW ISSUES**
- **Peak date off by one: FIXED.** There is a new optional `timing.peak_date`, copied from collect_signals, and Tata's is set. Without it, the code counts back from the day before the run. The page now says peak "29 Oct", and a test checks a 3-day gap.
- **"84 times in 100" (an AUC): FIXED.** It now reads "put a lasting trend above a fading one about 84 times in 100".
- **"NOW" plus "timeless" on the same card: FIXED.**
  - Label: "TIMELESS, news hook (publish by 28 Nov)".
  - Still-hot line: "Partly. The news is small (...), so we tell it as a timeless story with the news as the opening."
  - Top line: "3 timeless (2 with a news hook)".
- **Upstox date: FIXED** (S48 is now 17 Apr 2026).
- **Real long-term viewers: FIXED.**
  - `collect_comments.real_viewer_filter` leaves out the channel's own comments, exact copies, and comments with links, phone numbers or promotion.
  - Each theme gets a `weight` (comments plus likes/10), and `filtered_out` is saved.
  - audience_themes.md and SKILL.md A4 explain it: account age is not public, so likes stand in.
  - On the cached 14 Nov comments it left out 5 of 992, all channel posts, so the counts are unchanged.
- **Jargon: FIXED.**
  - Gate reasons now read "not about our viewers' own money or life". The page drops the gate code and the score; scored.json keeps both.
  - "wallet stake" and "self-relevance" are added to JARGON and plain_words.md.
  - The routes line now says "money link to Tamil viewers". make_page prints no WARN.
- **"Worse than a coin": FIXED** in model_card.md (3 places) and the dossier README.
- **Page length: NOT FIXED (optional).** It is unchanged: 3.00 screens at 375x812, 2.84 at 390x844, 3.11 at 360x800.
  - My first edits pushed it to 3.04, so I brought it back with shorter wording.
  - Moving the "Enough for a long video?" plan into Details would give some room. I left the plan on the card because the user stressed long-video scope.
- **Shorts lane and Reddit fallback: NOT DONE.** Both are still untested on the 14 Nov run.
- **6 other skills fail validation, and the validator exits 0: NOT FIXED.** This is your call.
- **Not touched:** weights.json still describes the old OPEN GAP rule.

**Result:** GO: Tata 65, bank 63, A2B 58, theatre 57 (below the page limit). MAYBE: TVS 71, recharge 64, tea 62. Dropped: gold, GTA, Nvidia. The verdicts are the same as before.

**FILES CHANGED**
- SK/scripts: tf_model.py, make_page.py, selftest.py, collect_comments.py, collect_signals.py
- SK/SKILL.md, SK/evals/evals.json, SK/assets/candidates_example.json
- SK/references: audience_themes.md, candidates_schema.md, model_card.md, plain_words.md, scoring_rubric.md, timing_rules.md
- R/channels/nukeit/research/topic_finder/2026-11-14/candidates.json and scored.json; R/channels/nukeit/research/topic_finder/prediction_log.csv
- R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html
- R/Strategy/nukeit/2026-11-14_topic-finder-research/: README.md, example_topics_page_2026-11-14.html, model/audit1.json, model/audit2.json, model/m3_backtest.md, model/m4_after_audit.md, model/m5_v12.md, research/01_our_videos.md to research/05_packaging.md
- R/deliverables/channel_skills_master_2026-11-05.zip, plus the snapshot files rebuilt by build_snapshots.py

**CHECKS** (F3/run_all.sh runs them all again)
- selftest.py: 130 of 130, exit 0 (11 new checks).
- Python 3.11: syntax_check (ast feature_version 3.11, nested f-strings, 3.12 APIs) gives 12 of 12 ok; fstring311_check exits 0. The only non-stdlib import is playwright, inside a try.
- validate_skills nukeit-topic-finder: 0 errors (1 warning, description 1,006 characters). All skills: 7 errors in the same 6 other skills, exit 0.
- build_snapshots.py: exit 0. build_zip.py: exit 0, 343 files, 7.2 MB.
- The inner upload zip has 36 files, byte-identical to disk, with no pycache.
- Offline example from the extracted zip (dead proxy, CLAUDECODE unset): exit 0, MODE=CODE_OFFLINE, page byte-identical to the dossier example.
- Today's run rescored in a temp folder: the page is byte-identical.
- Style scan: no dashes or emojis in the changed files or pages.

Everything else is in F3:
- progress.txt
- the patch_*.py, apply_cand_fixes.py and scrub_paths.py scripts
- before/ (backups)
- the *_out.txt logs
- page_375_fix3.png