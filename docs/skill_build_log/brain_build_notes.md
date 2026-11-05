# Build notes: the channel-strategy-brain skill (4 Nov 2026)

Builder: Layer 3 agent for deliverable 7 (`docs/skill_build_log/00_request_and_plan_2026-11-04.md`). Output: `.claude/skills/channel-strategy-brain/`. No git commands were run; no file outside the skill folder and this note was changed.

## 1. What I read (in full)
- `docs/skill_build_log/00_request_and_plan_2026-11-04.md`, `01_forensics_brief.md`, `02_verification_brief.md`, `03_builder_brief.md`, and (when it appeared mid-build) `04_mission_page_brief.md`.
- `docs/strategy_brain_framework.md` (all 12 sections: panel, 15 rules, data levels, derived metrics, 8 passes, 5-round loop, 30 lenses, measurement kit, rubric, 10-year-old rules, templates, red flags and gates, calibration, gaps).
- `docs/strategy_skill_requirements_from_user.md` (Parts A to H).
- The Think School v2 skills in `docs/skill_build_log/thinkschool_account_skills_v2/` (the quality bar).
- `channels/epaphraa/research/strategy_decode/MASTER_DECODE.md` sections 0 to 2, 10, 14 to 17 and the section list; the NukeIt MASTER_DECODE section list; the head of `channels/nukeit/research/strategy_decode/research_method.md`; one Think School forensics file.
- `channels/thinkschool/research_engine/Case_Study_Machine.html` (structure and CSS tokens).
- `CLAUDE.md` sections 3 to 7, `tools/README.md`, `tools/youtube_captions/YouTube_Transcript_Runbook.md`, `tools/tanglish_whisper/` (header of `transcribe_tamil.py`, `TANGLISH_INSTRUCTIONS.md`), `tools/transcribe_skill/SKILL.md`, `tools/refresh_youtube_stats.py`, `channels/_template/`, `channels/README.md`.
- The account fact-checker skill's SKILL.md (verification ideas: evidence bar, claim map, disproof search).

## 2. What I built
| File | Lines | What it holds |
|---|---|---|
| `SKILL.md` | about 250 | Frontmatter (description 965 characters, English and Tanglish triggers), what comes back, inputs table, scope ladder, 12 never-break rules, Steps S0 to S12 with "done when" tests, the 5-round loop, time boxes, with and without subagents, 10-year-old rules, worked-example paths, 12 quality gates, don'ts |
| `references/pipeline.md` | about 340 | The map S0 to S12, time boxes and the 70 / 30 split, every step in detail, rounds mapped to steps, fan-out patterns, STATUS.md resume rules, subagent briefs B1 to B8 (reader, checker, synthesizer, panel, page builder, skills builder, critic, replicator) |
| `references/lenses.md` | about 360 | The 12-seat panel, lens-to-deliverable map, all 30 lenses (question, measure, evidence and data level, find, good, output, seats, trap, repo example), scoring and the index |
| `references/evidence_rules.md` | about 230 | Tags and grades, data levels with greyed-out lenses, the 15 rules, derived metrics (with the neighbour outlier ratio), noise floor methods, sample-size wording, the many-tests trap, confounds, the one tier rule, snapshot hygiene, transcript quality, quote policy, claim verdicts, wording templates, 30 red flags |
| `references/measurement_kit.md` | about 165 | `measure.py` commands and test results, the counts, hand timing markers, phrase-bank seeds for Tanglish, Telugu, Hindi and English with a discovery method, beat-word budgets, snippets (metadata, hours, inside-era contrast, splitting combined files) |
| `references/deliverable_specs.md` | about 195 | Paths, skill format rules, the mission page (sections, design rules, voice, publishing), research skill and script skill requirements (all of 03_builder_brief sections 3 and 4), acceptance checklists, copying rules, the taste layer |
| `references/ten_year_old_rules.md` | about 120 | 10 rules, section shape, number pictures, saying how sure we are, before and after, glossary |
| `references/templates/` | 7 files | MASTER_DECODE, strategy card (13 sections), forensics card (A to I + batch summary), verification and atlas, research SKILL.md, script SKILL.md, mission page HTML |
| `scripts/measure.py` | about 550 | Standard library only: `baseline`, `transcripts`, `corr`, `reposts`, `starts`, `sweep` |

## 3. Decisions and why
1. **One pipeline, not two.** The framework's 8 passes and the 4 Nov multi-layer build method overlap. I merged them into S0 to S12 so the brain repeats exactly what we did for NukeIt, Epaphra and Think School: forensic read (S3, forensics card), web verification with error catalogue and atlas (S4), build (S9), critique twice with a replication test (S10, S11), polish (S12).
2. **Two cards per video from one read.** The strategy card (what works) and the forensics card (where facts come from) need the same reading. One reader writes both, so every word is read once and nothing is skipped.
3. **The 5 rounds mapped onto steps** (R1 to R3 on the decode, R4 on the skills, R5 at polish) instead of five extra loops, so the rounds have a clear job and a place in the change log.
4. **"The answer" is a fixed section** (S8, MASTER_DECODE section 1, mission page section 3) in the user's own words: what people are willing to watch, what worked, what people skip. This is the user's core ask.
5. **The L0 rule:** with transcripts only, the brain fetches L1 metadata first (yt-dlp, free), because "what worked" needs views.
6. **A runnable measurement script** instead of only snippets, so a new account gets the same numbers. Tested against the Epaphra decode (section 5).
7. **A capped replication test** (research layers L0 to L3 and L7, then the full script pass). A full 60 to 120 minute research run inside every critique round would push the build far past 30% of the effort; the test's job is to find gaps in the instructions, not to produce a dossier.
8. **Time boxes are marked as estimates (I).** I could not measure the 4 Nov runs. STATUS.md logs real times so the table can be corrected after the first real use.
9. **The mission page spec keeps 23 sections** (framework 9.3 plus requirements E4), with permission to merge thin ones; the 10-section grouping in `04_mission_page_brief.md` is listed as an accepted alternative (same content).

## 4. Tests run
- `measure.py baseline` on Epaphra (41 case studies, snapshot 23 Oct 2026): median 178,318; Q1 96,072; Q3 283,029; like rate 3.53%; comment rate 0.155%; era medians 2024 63,486, 2025 133,587, 2026 209,656; Fri 17 and Tue 11; Tue 199,260 vs Fri 191,151; 24 of 41 in the 15:00 IST hour. All match MASTER_DECODE section 2 and 5.
- `measure.py transcripts` + `corr` (inside 2026, n=28): numbers a minute median 2.4 (decode 2.4); words in the first 60 s rho +0.41 (decode +0.39); you/we ratio +0.43 (decode +0.40); length -0.13 (decode -0.13); numbers a minute -0.17 (decode -0.23; counting rules differ).
- NukeIt long-form (7 files) and 199 Think School transcripts (split from the combined file with the kit's snippet: 199 files from 199 headings) both run.
- `reposts` (0 pairs on Epaphra, as expected), `starts` (finds "aanaa", "aanaal", "namma", "ippo"), `sweep` (0 hits on the skill; 18 dash hits on Case Study Machine, which matches requirement E3.9).
- Telugu script: whitespace tokens keep vowel signs inside words; phrase boundaries match "కానీ" but not "కానీలో"; Tanglish "video-va" still matches "video".
- yt-dlp `NA` values in a TSV load without errors.
- The mission skeleton rendered with headless Chrome at 1280 px and 390 px and was looked at: no page overflow (only the video-map bar, inside its own scroll box, is wider), stacks at phone width.
- Not tested: the yt-dlp `--print` metadata command with `timestamp` (no network run), the Whisper copy for other languages, a full live run of the brain on a new channel.

## 5. Self-critique round (a new account, a fake Telugu finance channel with 30 videos)
| # | Gap found | Fix |
|---|---|---|
| 1 | Our scripts may be in a different language from the decoded channel (decode Telugu, write Tamil). The skill assumed they match | S0 now asks the script language and audience; specs say the structure is copied but the phrase bank, anchors and local angle come from the target audience |
| 2 | NukeIt-only rules (Prabha and Swetha, Tanglish, title templates) could leak into a Telugu channel's skills | "Never carry one channel's taste rules to another" in SKILL.md S9 and deliverable_specs section 8 |
| 3 | A new computer has no `yt-dlp` on the path | S1 says run the repo setup and call yt-dlp through the venv |
| 4 | The url list for the metadata command was not explained; yt-dlp prints `NA` | Added the `cut` and `sed` line; the script now skips `NA`, `None`, empty |
| 5 | Python's `\w` splits Telugu (and Tamil, Hindi) words at vowel signs, breaking `starts` and `reposts` | Whitespace tokeniser and script-neutral phrase boundaries; tested |
| 6 | Seed phrase lists are Roman, so native-script transcripts get near-zero phrase counts | measurement_kit section 4 step 5: build the bank in the transcript's script, or convert to Roman first |
| 7 | Combined transcript files (Think School style) were not handled; the first snippet's id regex collided (176 files from 199) | New snippet reads the id from URL lines and never overwrites (199 from 199); the parser skips Markdown metadata bullets |
| 8 | Instagram-only channels and machines without an NVIDIA GPU had no route | Added the Apify reel scraper (paid, capped, ask) and `tools/cloud_gpu/` rows |
| 9 | 200-video channels (Think School size) would need huge card work | Big-channel rule: every word still read; offer full cards for all (default) or full cards for hits, misses and 1 in 3 of the middle with compact rows for the rest |
| 10 | Testing 20 or 30 card fields on 30 videos finds "patterns" by luck | The lottery-trap rule in evidence_rules section 6 and SKILL.md S5: report how many fields were tested; a scanned pattern is C until it has n of 5 or more per side, a mechanism and a second signal |
| 11 | The replication test as written (a full 60 to 120 minute research run) did not fit the time boxes or the 70 / 30 split | Capped test run; time table rebuilt (decode about 13 hours of agent effort vs build about 7: about 65 / 35, so the text says lean to the top of the decode boxes) |
| 12 | The scope ladder said 4 to 7 hours, contradicting the time section | Both now say 6 to 10 hours for the full build, 4 to 6 for the decode, marked as estimates |
| 13 | "Inputs it accepts" was spread across steps; pasted transcripts and screenshot metadata were not handled | An inputs table in SKILL.md (save pasted text to files first, never keep work only in chat; typed numbers to a TSV marked "typed by user") |
| 14 | Atlas for overlapping topic types would be rebuilt from zero | S4 starts from a finished channel's atlas as leads and re-opens every URL |
| 15 | Step names "Step 0" and "S0" were mixed | One note in SKILL.md: Step 0 = S0 |
| 16 | Skeleton SKILL files had a comment above the frontmatter (would break a skill if copied as is) | Frontmatter moved to line 1 |
| 17 | The S12 dash check used literal dash characters in a grep command (it would fail the house rule itself) | New `measure.py sweep` subcommand, written with escapes |

## 6. Open questions for the user
1. For a channel we only study (not ours), whose name do the new scripts carry? The skill asks once in S0; the default is the user's own channel if named, else "our channel".
2. Big channels: full cards for every video (default, slow) or the stratified option? The skill asks each time.
3. The time boxes are estimates. After the first real run, should we replace them with the logged times? (The skill says yes.)

## 7. Found in passing (outside this build)
- `tools/refresh_youtube_stats.py` defaults point at `<repo>/nukeit/data/...` (the folder is `channels/nukeit/data/`), so running it with no flags fails with "Video list not found", although `tools/README.md` section 5 says it runs without flags. It also does not save `timestamp` (upload time of day). The brain works around both (always pass `--list` and `--out`; pull `timestamp` with yt-dlp `--print`). Suggested as a separate fix.

## 8. What a critic should test first
1. Run `measure.py` on the repo's Epaphra and NukeIt data and compare with their MASTER_DECODE files.
2. Hand `pipeline.md` brief B1 to a fresh agent for 3 Epaphra videos and compare its cards with `channels/epaphraa/research/strategy_decode/cards/`.
3. Walk a non-Tamil channel through S0 and S1 (language, script language, transcription path, phrase discovery).
4. Check `deliverable_specs.md` sections 4 and 5 line by line against `03_builder_brief.md` sections 3 and 4, and section 3 against requirements Part E and `04_mission_page_brief.md`.
5. Fill the mission skeleton with real Epaphra numbers and render it at 390 px.
