# Master round 5: self-sufficiency, the brain in every skill, final audit and the zip (5 Nov 2026)

**Goal (user, 5 Nov):** "even when I'm not having the transcription later, if I'm having the skill only, it should be sufficient"; "brain also... put into every skill file"; one zip for Think School, NukeIt and Epaphra, in GitHub and in chat.

## 1. Self-sufficiency scan (E)
Every SKILL.md was read for instructions that need a file outside the skill folder. Gaps found and fixed:

| Gap | Fix |
|---|---|
| NukeIt research reads `docs/STATS.md`, the topic backlog (DO NOT PITCH) and the long-form DO NOT SAY list from the repo | `nukeit-research/references/channel_memory_snapshot.md` (copied 5 Nov; the live files win when the repo is open) |
| Think School research keeps a house fact sheet in the repo | `thinkschool-research/references/house_fact_sheet_snapshot.md` |
| Repeat checks used repo indexes | already covered: each `per_video_research.md` lists every video with date and views (12 + 68 NukeIt, 41 Epaphra, 199 Think School); SKILL.md now says so |
| Research L0 and L3 read the script skill's `script_patterns.md` and `storytelling_craft.md` | copies in `<ch>-research/references/from_script_skill/` |
| NukeIt script PDF used `tools/make_script_pdf.py` | copy in `nukeit-script/scripts/make_script_pdf.py` (needs reportlab) |
| No worked example inside the skills | `references/examples/` in all 6: the test dossier, claim log, `brief.json`, `brief.html`; the script skills add the 2 passing scripts |

All bundles are rebuilt by `docs/skill_build_log/master_v2/build_snapshots.py` (re-run it after the live files change).

## 2. The brain (E)
- The brain did not yet know rounds 1 to 4. It now has: SKILL.md Step 5b (count spoken words only; label every video's structure; re-read exemplars; story decode; research by pattern), the master v2 parts of both skills in Step 9, the end-to-end test in 2 patterns in Step 10, gates G13 to G15; `pipeline.md` S5b and S10 items 6 and 7 (the 2-pattern test and the self-sufficiency check); `deliverable_specs.md` research items 12 to 14 and script items 17 to 20; both skill skeletons list the new files and passes.
- A full copy sits in every channel skill at `references/brain/` (`BRAIN.md` without frontmatter, so it never loads as a second skill, plus its references and `scripts/measure.py`). Each SKILL.md says when to use it.

## 3. Standalone test (E)
The 7 skill folders were copied outside the repo (no transcripts, no repo files) and run with `python3 -I`:

| Run | Result |
|---|---|
| `make_brief.py` on each bundled example (3) | all "Readiness: OK" |
| `check_script.py` on the 6 bundled scripts | all clean (after 2 fixes below) |
| `measure.py --help` from a bundled brain | runs (standard library only) |
| The same from inside the unzipped download | clean |

Fixes found by this test: the T2 example script still said "India's biggest cinema company" (unranked) and stated a PARTLY GST point as fact; both fixed. The checker no longer scans bracketed production notes for superlatives.

## 4. Final audit (E)
- Frontmatter: 7 skills, every description under 1,024 characters (largest 1,009, `epaphra-research`); no nested SKILL.md (the brain copies are `BRAIN.md`).
- Every backticked `references/...` and `scripts/...` path in the 6 channel SKILL.md files exists in its folder.
- Em and en dashes in skill files: 0. Secrets: none found. Skills total 5.9 MB.

## 5. The zip
`deliverables/channel_skills_master_2026-11-05.zip` (4.9 MB, 228 files; built by `docs/skill_build_log/master_v2/build_zip.py`, fixed timestamps so the same input gives the same zip):
- `README.md` (install and use, simple words);
- `skills/` (the 7 folders);
- `claude_ai_upload/` (one zip per skill for the Claude app);
- `mission_pages/` (NukeIt, Epaphra);
- `sample_outputs/` (3 briefs as HTML and PDF, 6 scripts).

## 6. Open for the user
- Agree one fixed sign-off line for NukeIt and Codebasics long-form (slots are marked in the drafts).
- The test scripts are drafts for testing the skills, not approved scripts.
- Tier 1 pages listed in each test dossier still need opening before recording (this cloud session could not open web pages directly).

## 7. Addendum: hard research rules (5 Nov 2026, after round 5)
The user asked for the research time and the checking depth to be hard rules, because research will run in Claude Code. Added `scripts/research_guard.py` (60 to 120 minute clock by type and category; 3 to 5 logged checks per claim; resolve; eliminate) to all three research skills, wired into `make_brief.py` (GAP without a finished clock or with any cited claim that is not VERIFIED by enough independent checks) and `check_script.py` (ERROR). Tested on a mock run: a run before its minimum is refused, an eliminated claim blocks the brief, and a clean run passes. The three test briefs are marked legacy. Zip rebuilt under the same name.
