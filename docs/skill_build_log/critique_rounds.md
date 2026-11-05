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

## Still open (honest gaps)
- No live end-to-end test run of a 60 to 120 minute research job yet (skipped to save tokens). Best test: in a fresh session, ask `/nukeit-research` for one backup topic (for example Purattasi chicken prices) and compare the dossier with the gates.
- Think School views and dates are not in the repo; www.youtube.com is blocked in this cloud session. Run `tools/refresh_youtube_stats.py` on the laptop to add them, then re-rank the hook library by views.
- Source atlas URLs marked "(not opened)" were not opened in this session (shell egress blocked); open them on first use.
