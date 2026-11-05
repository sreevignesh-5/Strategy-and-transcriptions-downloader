# Critique rounds (5 Nov 2026, one agent)

## Round 1: requirements check (every skill against `03_builder_brief.md` sections 3 and 4, and `docs/strategy_skill_requirements_from_user.md` Parts C and D)

| Item | NukeIt | Epaphra | Think School |
|---|---|---|---|
| Dossier + claim log saved in the repo | yes | yes | yes |
| Two modes (topic finder + deep research) | yes | yes | yes (topic finder is lighter: no views or dates exist for Think School) |
| 60 to 120 minute layered run with time boxes and exit tests | yes | yes | yes |
| Source atlas + research paths | yes | yes | yes |
| Error catalogue from the channel's own mistakes | yes (12 patterns) | yes (12) | yes (14) |
| Fact-check protocol and status words | yes | yes | FIXED: status words added to L5 |
| Gates with counts | yes | yes | yes (v2 gates + v3) |
| Script: 30-minute passes, neck, beat maps, hooks, knots, explanation, stories, voice, endings | yes | yes | yes (v2 measured norms kept in full) |
| Script: annotated real examples + a new example | yes (Karex, IPL, Reel 1, new UPI reel) | yes (Gold, Tiredness, new opening) | FIXED: #001 and #002 annotated, new file |
| Script: fill-in template + scorecard | yes | yes | FIXED: template added; v2 final checks are the scorecard |
| User taste rules separate from channel rules | yes (`user_taste.md`) | house rules; NukeIt rules when the script is for NukeIt (FIXED: launch line note) | house rules |
| One-agent rule (user, 5 Nov 2026) | yes | yes | yes; brain FIXED (default one agent) |

## Round 2: replication test on held-out videos (not used as annotated examples)

| Channel | Held-out video | Would the research skill have found its sources? | Would it have caught its errors? | Would the script skill give its shape? |
|---|---|---|---|---|
| NukeIt | Who Really Runs India? (KS7AELgcSwA, 105,913) | Yes: atlas section 9 has the MoPA gazette, the Constitution, ECI turnout; research path "Government and power"; field request for vox pops | Yes: L5 question 4 (latest rate) catches the stale ₹70,000 allowance (now ₹87,000); question 5 (mechanism from the rulebook) catches the PM and RBI power claim | Yes: hook H6 (viewer inside the system), cast idea (an employer hiring an MP), held-back match at 58%, "neenga dhaan" bookend |
| Epaphra | How to Choose a Leader (iYBzPI0sHx4, 289,174) | Yes: field lane (a school election), atlas C3 (ECI, NOTA rules, Constitution) | Yes: error pattern 2 (wrong actor: state vs central powers) and pattern 1 (voter count vs share) | Yes: frame "field experiment, then expert answer"; hook 7; calm "you decide" close; 1.107% comment rate fits the TN politics pillar |
| Think School | #005 Bhutan Found a Money Glitch | Partly: the atlas had no national power or crypto-holding sources. FIXED: "Energy, power and crypto" section added | Yes: unit and conversion checks (tariff per unit, Bitcoin per kWh) | Yes: World Shock or X-Ray family, mystery hook, map, unit economics, India call-out ending |

## Round 3: rule sweep (mechanical)
- Em and en dashes: 0 in every skill file, every verification log and every build-log file (script check).
- Emojis: only inside NukeIt's own title templates (allowed by CLAUDE.md).
- Frontmatter descriptions: all under 1,024 characters (754 to 1,009).
- Quotes from transcripts: short connectors and lines under 15 words; no `[unclear]` lines quoted.

## Round 4: end-to-end test runs and an automatic audit (5 Nov 2026)
- Full test runs of all six channel skills on fresh topics; gates, catches and fixes in `test_runs.md`. 16 new guardrails folded into the error catalogues (NukeIt 15 questions, Epaphra 15, Think School 16), the script fact gates, and the strategist brain (`evidence_rules.md` section 15, pipeline S10 step 5).
- Audit script over all 7 skills: frontmatter names and description lengths OK (754 to 1,009 characters); 0 dashes; no "Host" speaker label; referenced files all exist (the brain's template paths are now written in full as `references/templates/...`).
- Epaphra's and Think School's branded lines appear in the per-video banks only as decoded evidence; each bank now opens with a "never use these" line. The bank generator was made deterministic (ties sorted), so reruns only show real changes.

## Round 5: cold read as a skeptic (5 Nov 2026)
- Every SKILL.md re-read against the original request (every word decoded; sources and websites; mistakes fixed; 60 to 120 minute layered research in original sources; about 30 minute scripts with the same stories, analogies and words; Think School enhanced; everything in GitHub).
- Fixed: stale evidence counts (now 25, 22 and 16 live checks plus a test run each); a length check added to every script skill's self-score; per-unit walks must be written as a table and add up.
- The long-form fact log's DO NOT SAY list now carries the two CSK catches.

## Still open (honest gaps)
- Done in round 4: end-to-end test runs for all three channels (`test_runs.md`). Still worth doing on the laptop: the same tests with web pages opening normally, to meet the Tier 1 gates with opened documents.
- Think School views and dates are not in the repo; www.youtube.com is blocked in this cloud session. Run `tools/refresh_youtube_stats.py` on the laptop to add them, then re-rank the hook library by views.
- Source atlas URLs marked "(not opened)" were not opened in this session (shell egress blocked); open them on first use.
