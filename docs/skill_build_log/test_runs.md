# Skill test runs (round 4, 5 Nov 2026)

Each skill was used for real, end to end, on a fresh topic. What it caught, what it missed, and what we fixed in the skill.

## Test run 1: NukeIt (nukeit-research, then nukeit-script)

- **Topic:** CSK without Dhoni (the long-form NOW pick from our approved brief; window now to 14 Dec 2026).
- **Outputs:**
  - dossier: `channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni/dossier.md`;
  - claim log (32 claims): `claims.jsonl` in the same folder;
  - long-form draft: `channels/nukeit/scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md` (about 820 words, 21 of 24);
  - reel cut: `channels/nukeit/scripts/reels/drafts/Reel_CSK_Dhoni_TEST_DRAFT.md` (about 115 words, 21 of 24).
- **Gates:**

| Gate | Result |
|---|---|
| L0 own-archive check | pass (20 Oct log, Report 6 reused, nothing re-researched blindly) |
| Tier 1 opened | PARTLY: Houlihan Lokey 2026 PDF read from the repo; CSK's own filing figures read through DT Next and Outlook Business (Tier 2 quoting the filing). Direct page opens were blocked in this cloud session |
| Every number twice | pass for the 13 numbers used on air |
| Error test on every claim | pass, 3 catches (below) |
| Story bank (real, dated) | 6 stories |
| Other side | written (CSK is not collapsing: value up 3.8%, profit still ₹161.63 crore) |
| Script fact gate | pass after 1 fix |

- **What the skills caught (3):**
  1. **Revenue on two bases.** Our 20 Oct log said FY26 revenue ₹636.5 crore; other reports say ₹697.14 crore (consolidated). Now DO NOT SAY until the filing is opened.
  2. **Fiscal year vs season.** The ₹38 crore fall in BCCI money (FY26) pays for IPL 2025, when Dhoni played. Our approved brief links it to Dhoni's 2026 absence. We flag this to the user and do not change the approved text.
  3. **Period-mixed paradox line.** The first draft said "₹4 crore-ku 2.2 crore viewers" (a 2024 fee next to a 2023 peak). Fixed in both drafts.
- **What the skills missed, now fixed:**
  - `nukeit-research/references/error_catalogue.md`: new section 2c, and questions 14 and 15 in the L5 test (standalone vs consolidated; fiscal year mapped to its event; contrast pairs from the same period). SKILL.md now says 15 questions.
  - `nukeit-script/references/checklist.md`: 3 new lines in the fact gate (section C).
- **Weak points left (for the user's call):** no Tamil-unit scale line; no vox pop yet (field request in the dossier); the reel has no analogy or named idea.

## Test run 2: Epaphra (epaphra-research, then epaphra-script in our NukeIt identity)

- **Topic:** "200 free units and the 500-unit wall" (Tamil Nadu electricity bills, 2026). No repeat: Epaphra's 41 case studies and NukeIt's videos have no electricity-bill video (checked).
- **Outputs:**
  - dossier: `channels/epaphraa/research/dossiers/2026-11-05_tn-free-200-units/dossier.md`;
  - claim log (48 claims: 29 VERIFIED, 17 PARTLY, 2 UNVERIFIED): `claims.jsonl` in the same folder;
  - script: `channels/nukeit/scripts/longform/The_500_Unit_Wall_Script_DRAFT.md` (about 1,550 narrated words, about 10.5 minutes, plus about 4 minutes of planned field and expert segments; self-score 21 of 24).
- **The original finding:** the new 200 free units save at most ₹235 a bill, but they doubled the 500-unit wall: one extra unit now adds ₹478.40 (it was ₹243.40). A Chennai home read 8 days late paid ₹2,107 for 508 units; over 60 days it would have been about ₹1,242 (our estimate).
- **Gates:**

| Gate | Result |
|---|---|
| Tier 1 documents opened (15+) | FAIL: 1 (TNERC Tariff Order 6 of 2025, in the repo) plus the Act in fragments. Direct page opens are blocked in this cloud session. 8 Tier 1 documents listed in the dossier's Gaps to open before recording |
| Claims in the log (30+) | pass (48) |
| Hook, title, verdict numbers double-sourced | pass (the ₹478 wall is our calc from a table that reproduces 3 independently printed bills) |
| Real dated stories (4+) | pass (7) |
| Household model recomputed and reconciled | pass (matches 3 real bills to the rupee) |
| Field-proof plan (2+) | pass (4 planned) |
| Other side | pass (welfare value, falling per-unit gap, the court's own balance, whose white paper it is) |
| Script length vs target | first draft FAILED (9.4 min vs 15 to 17); fixed with a monthly-billing chapter, the over-500 homes, and timed field slots; header now states the real length |

- **What the skills caught (6):** part-year vs full-year (₹1,545.14 crore is 326 days of ₹1,730 crore); the regulator's rate vs what homes pay (₹4.95 vs ₹4.70); a disputed rate table settled by real bills; "flagged" vs "complaints"; a company's debt split per family; a lone newspaper-page copy (9.5 lakh complaints) kept out.
- **What the skills missed, now fixed:**
  - `epaphra-research/references/error_catalogue.md`: new section 2c and questions 14 and 15; SKILL.md and the source atlas now say 15 questions.
  - Blocked-page rule (a search-page read is PARTLY unless two outlets agree or it reproduces from a Tier 1 table or a real bill; only opened documents count toward the Tier 1 gate): added to `epaphra-research/references/dossier_and_protocol.md`, `nukeit-research/references/fact_check_protocol.md` (also the "two money figures compared" rule) and `thinkschool-research/SKILL.md`.
  - Length check in P3: added to `epaphra-script` and `thinkschool-script` (`nukeit-script` already checks the word budget in P4).

## Test run 3: Think School (thinkschool-research v3, then thinkschool-script v3, Codebasics identity)

- **Topic:** "₹19 per guest: how PVR INOX really makes money" (family B, Business X-Ray; format Genius-Move). No repeat in the 199 Think School videos (popcorn appears only as an analogy in one video).
- **Outputs:**
  - dossier (23 sections): `channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn/dossier.md`;
  - claim log (40 claims: 33 VERIFIED, 7 PARTLY; 26 quoted from Tier 1 filings): `claims.jsonl`;
  - script, version A: `channels/thinkschool/scripts/longform/PVR_INOX_Popcorn_Script_DRAFT.md` (about 1,700 words, 9.8 minutes, target 10);
  - house fact sheet: 5 new rows (`channels/thinkschool/research/house_fact_sheet.md`).
- **The original finding (company filings, our maths):** per guest visit PVR INOX keeps about ₹128 from the ticket and about ₹120 from food (food is 34% of income but about 48% of the ticket-plus-food gross profit), yet ends with about ₹19 profit, because three seats in four are empty and rent is about ₹21,800 per screen per day. It became net-cash positive (₹80.7 crore) after selling its popcorn brand 4700BC to Marico.
- **Gates:**

| Gate | Result |
|---|---|
| Anchor document read in full | pass (Q1 FY27 deck; call transcript and Q1 FY26 deck for the key sections) |
| Tier 1 opened | PARTLY: 3 company filings opened; the AMC 10-K, FICCI-EY report, GST notifications and the 4700BC filings read through search pages only |
| Figures for the length | pass (40 for 10 minutes) |
| 16-question test on every claim | pass after the round-3 additions |
| Title claim check | pass (one title dropped: "more from popcorn than movies" is false) |
| Script length vs target | pass after 2 added beats (9.4 to 9.8 minutes) |

- **What the skills caught (7):** reported vs lease-adjusted margin (33.6% vs 14.0%); KPI vs revenue (ATP includes GST); visits vs people; deck ratios that do not reconcile (₹21.9 crore gap); conflicting FY26 headlines; a chart read as an image to fix its labels; four draft-stage slips caught in the fact trace (₹62 for ₹67, an unranked superlative, an unlogged population figure, an editorial verb).
- **What the skills missed, now fixed:**
  - `thinkschool-research/references/error_catalogue.md`: section 2c and questions 15 and 16; SKILL.md now says 16 questions.
  - `thinkschool-script/SKILL.md` section 3: per-unit walks written as a table first and must add up; nothing enters the prose that is not in the ledger.
  - `nukeit-script/references/checklist.md` section C: the same rule for one-rupee walks.

## What the three test runs show (summary)
- The research skills found a real, original, checkable insight each time (the timeline trap in our own CSK brief; the doubled 500-unit wall; the ₹19 per guest).
- Every run hit the same limit: this cloud session cannot open web pages directly, so the Tier 1 gate was not met with opened documents. The skills now say exactly how to grade such numbers and what to open before recording.
- The fact trace (P6) caught errors the drafting pass made in all three scripts. It must never be skipped.

## Master round 4 (5 Nov 2026): the same chain in 2 patterns per channel
Six scripts from three research briefs: NukeIt L1 long-form and R1 reel (CSK), Epaphra-style P1 whodunit and P7 money trail (the 500-unit wall, NukeIt identity), Think School T1 chronicle and T2 framework X-ray (PVR INOX). Every first draft came out at 54 to 83% of its target length; the new `check_script.py` gate and per-beat word budgets in the brief brought all six to a clean pass. The briefs gained a readiness check (missing timeline, lessons without proof, one-sided stories). Full findings and fixes: `docs/skill_build_log/master_v2/R4_round_log.md`.
