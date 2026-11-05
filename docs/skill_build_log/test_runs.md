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
