# Master round 4: end-to-end tests, 2 patterns per channel (5 Nov 2026)

**Goal:** prove the chain topic, research skill, `brief.html`, script skill, script works in two different patterns per channel. Then fix every skill gap the tests expose. E = evidence (measured or found), I = our judgment.

## 1. What was tested

| Channel style | Pattern | Brief | Script | First pass | After fixes |
|---|---|---|---|---|---|
| NukeIt | L1 system X-ray (long-form) | `channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni/` | `channels/nukeit/scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md` | 460 words, about 3 min (header claimed 820 words, 5:40) | 778 words, 5.1 min (86% of 900): clean |
| NukeIt | R1 guess ladder (reel) | same | `channels/nukeit/scripts/reels/drafts/Reel_CSK_Dhoni_TEST_DRAFT.md` | 104 words, 45 s | clean (reel band 100 to 130) |
| Epaphra (NukeIt identity) | P1 whodunit | `channels/epaphraa/research/dossiers/2026-11-05_tn-free-200-units/` | `channels/nukeit/scripts/longform/Who_Made_Your_EB_Bill_P1_DRAFT.md` | v1 617 words (about 4 min vs 9 to 10); v2 942; v3 1,141 | 1,478 words, 9.7 min (102% of 1,450): clean |
| Epaphra (NukeIt identity) | P7 civic money trail | same | `channels/nukeit/scripts/longform/The_500_Unit_Wall_Script_DRAFT.md` | 1,476 words + 3.2 min field = 12.2 min (77% of 15 to 17 min) | 1,702 words + field = 13.6 min (86%): clean |
| Think School (Codebasics identity) | T1 in-medias-res chronicle | `channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn/` | `channels/thinkschool/scripts/longform/PVR_INOX_Comeback_T1_DRAFT.md` | v1 1,145 words (55%); v2 1,645 (82%) | 1,827 words, 10.6 min (91% of 2,000): clean |
| Think School | T2 framework X-ray | same | `channels/thinkschool/scripts/longform/PVR_INOX_Popcorn_Script_DRAFT.md` | 1,653 words | 92% of its own 1,800 target: passes |

All lengths are measured by the new `check_script.py` on spoken words (claim ids, production notes and speaker labels removed) at each channel's measured speed.

## 2. Findings and fixes

### F1. Every first draft was short (E)
Six of six first drafts landed at 54 to 83% of their target, including drafts written deliberately to a word budget. Timestamps in headers were guessed and ran up to 2x ahead of the words.
**Fix:**
- New `scripts/check_script.py` in all three script skills (identical copies). It counts spoken words per beat against the brief's word budget, adds planned field segments with a stated length, rewrites `[mm:ss]` stamps from real word positions (`--stamp`), checks claim ids against `claims.jsonl` (FAILED or UNVERIFIED = error, PARTLY needs a hedge, including Tanglish hedges such as "report pannudhu", "namma kanakku"), DO NOT SAY (a negated correction is allowed), superlatives with no id in the paragraph, and dashes. Exit code 1 blocks.
- The P3 step of all three script SKILL.md files now runs it and says how to expand a thin beat: researched substance (a scene, the arithmetic, a second voice's guess, a history layer, the other side), never filler.

### F2. Our own round 1 word counts were inflated (E, corrected)
The corpus loader counted timestamp tokens (`[0:04]`) and `[?]` marks as words for the subtitle-based corpora. Corrected on spoken words only:

| Corpus | Round 1 (wrong) | Corrected |
|---|---|---|
| NukeIt reels | median 131 words, 2.64 words a second | median 107 words in 45 s, 140 words a minute (50K+ reels: 107 words, 45 s) |
| NukeIt long-form | 12,776 words; skills said 145, then 168 a minute | 11,310 words; median 949 a video; 152 a minute |
| Epaphra | 121,721 words | 108,150 words; median 2,649 a video; 163 a minute |
| Think School | 677,368 | 675,864 (no timestamps; tiny change from tokens with no letters) |

**Fix:** `docs/skill_build_log/master_v2/corpus.py` counts spoken words only; `corpus_index.json` regenerated. NukeIt script files (`SKILL.md`, `script_patterns.md`, `beat_maps.md`, `template.md`, `checklist.md`), `nukeit-research/references/dossier_template.md`, the NukeIt mission page and the memory note now say: reels 100 to 130 words (median 107), long-form about 152 words a minute (760 to 1,060 words). Epaphra and Think School script skills now state 163 and 173 words a minute with the median video length. The checker uses these speeds.

### F3. Briefs that passed the round 3 checks still left the writer to fill gaps from memory (E)
The PVR brief had no timeline for a chronicle, its "three lessons" row had no claim or story, and its "parallel fates" merger story had only one side's numbers. The script fell back to generic analogies (a restaurant, an airline).
**Fix:**
- `make_brief.py` (all three research skills) runs a **readiness check**, printed and shown at the top of the page: the pattern is set; the pattern's own sections exist (timeline, toy model, money map or mechanism, by pattern); every beat has evidence; each lessons beat has 2 or more ids; no FAILED or UNVERIFIED claim is cited; PARTLY claims are listed; word budgets add up. A GAP blocks the hand-off.
- `brief_schema.md`: `touch_points[].words`, `patterns[].length`, and quality rules 6 to 9.
- Research SKILL.md L7 in all three: write word budgets, fix every GAP by going back to its layer, hand off only at "Readiness: OK". L0: a dossier researched before its pattern was chosen gets a targeted pass first.
- The PVR brief got the research it lacked: T45 to T53 (PVR Anupam 1997, the Village Roadshow joint venture, Anupam's closure, Carnival Cinemas' NPA and sale, Costco's FY2025 membership fees, IndiGo's FY25 load factor, INOX's FY21 loss), a 12-row timeline, 4 new stories with telling notes, and new DO NOT SAY rows.

### F4. The whodunit pattern needed two orders (E)
The channel uses both: "re-understand the obvious" (Rape: the obvious suspect last) and "clear the obvious, reveal the hidden" (Dark skin: history last). The round 1 instruction only described the first.
**Fix:** `epaphra-script/references/script_patterns.md` P1 now has Order A and Order B with when to use each, plus two tested devices: **detective arithmetic** (each suspect explains part of the total; the remainder points to the next suspect) and a **jury voice** (in NukeIt identity, Swetha guesses each culprit, so NukeIt's guess-and-kill engine runs inside Epaphra's long mystery).

### F5. The chronicle pattern needed variants (E)
**Fix:** `thinkschool-script/references/script_patterns.md` T1 now covers: a comeback without a rival (the diagnosis becomes the survivor's money X-ray); sequence is not cause (give the size of each move against the size of the change); lessons need researched proof; re-entry at the origin scene; a same-industry cautionary tale as the third lesson.

### F6. Accuracy slips caught in the tests (E)
- Unranked superlatives: "India's biggest cinema company" (2021), "IPL history-laye periya deal". Removed; the checker now flags superlatives with no id.
- "In its best quarter" (unverified) changed to the dated quarter.
- A PARTLY claim said as fact ("these include GST") changed to "by our maths, most of that gap is GST".
- "It sold the popcorn brand, and then the debt fell" implied cause; the script now says the ₹226.8 crore sale explains only part of a ₹790 crore fall.
- "Central rights are CSK's biggest income" rested on an unconfirmed revenue figure: removed.
- "CAG" was ambiguous (the Chennai consumer group, not the national auditor): now "Chennai-la irukka consumer group CAG".
- A stray Tamil-script character inside Tanglish ("poறom"): fixed.
- The approved CSK opening was kept unchanged, as the user's rule requires.

### F7. The brief was unreadable on a phone (E)
At 390 px the touch-point table squeezed into columns about 40 px wide. **Fix:** tables become labelled stacked cards under 640 px (`data-label` per cell); desktop stays a table. Checked at 390 and 1280 px.

### F8. Checker false positives found and fixed (E)
A correction that negates a DO NOT SAY claim ("Idhu 3.7 lakh complaints illa") is now a note, not an error. Tanglish hedges count. Reel detection uses the path, not "Layer" headings (NukeIt long-form also uses Layers). A script's title block is no longer counted as a beat. Budgets from the recommended pattern are not applied to an alternative pattern's draft.

## 3. What round 5 must do
- Self-sufficiency: confirm each skill works with no transcripts in reach (everything extracted is inside `references/`).
- Put the brain inside each skill.
- Final audit (dashes, references, frontmatter, scripts run from a clean copy), the zip with install steps, push, and send.
