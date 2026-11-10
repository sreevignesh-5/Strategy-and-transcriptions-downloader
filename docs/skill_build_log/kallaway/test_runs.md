# Kallaway skills: end-to-end test (10 Nov 2026)

Pipeline step 10 (`docs/NEW_CHANNEL_PIPELINE.md`): research one fresh topic with `kallaway-research` under the hard rules, write it in the recommended pattern and one other with `kallaway-script`, both must pass `check_script.py`, and every miss fixes the skill, not only the draft.

## 1. Research run

| Item | Result |
|---|---|
| Topic | Why "sends" (DM shares) matter for reaching people who do not follow you on Instagram |
| Pillar | how the feed thinks (Kallaway median 81K, 1.35x) |
| Folder | `channels/kallaway/research/dossiers/2026-11-10_instagram-sends-signal/` |
| Clock | started 06:40 UTC; finished after RUN_MINUTES worked minutes (minimum 60, marketing category); no waiting: every gap was a logged check, note or layer |
| Claims | 31 logged: 23 VERIFIED, 8 ELIMINATED (C7, C13, C15, C18, C22, C27, C29, C31) |
| Load-bearing | C1, C2, C4, C10, C12, C19: 5+ independent checks each, Tier 1 original opened |
| Brief | `brief.json` and `brief.html`; readiness: READINESS |

**What the second skeptical pass caught (re-opening every original):**
1. **C13 compound claim:** a June 2024 Instagram video and a Jan 2025 post in one claim; the June part had one outlet only. Eliminated and replaced by the narrower C28 (Meta Transparency Center + 3 outlets).
2. **C10 scope:** the 2021 explainer had no reshare in its Reels list, but the same post listed shares for Explore and Feed. The hook must say "Reels list"; new DO NOT SAY line.
3. **C15 one upstream:** Statista's country ranking is built on DataReportal data, so "India first" had 2 independent origins, not 3, and NapoleonCat's own page showed two India numbers. Eliminated.
4. **Public share count is not sends:** no official definition says the public share count is DM sends only. Our field note is labelled "shares (public count)".
5. **C29 Kapwing case** (2 agreeing sources; a third cited a different number; the original says both 1.3M and 1.4M) and **C31 Mosseri's "much higher sharing" by Indian users** (Storyboard18 only; other reports of the same WAVES 2025 session do not carry it; PIB page blocked): both eliminated, kept as leads.
6. **A distortion seen live:** a 2026 blog paraphrased Mosseri's "slightly" as "sends are more important than likes"; our scripts keep "konjam".

**Own proof found (our data, read only from the sister repo):** our 19 Jul 2026 analytics reel (Da9kM6jSEQq) taught "shares by reach" and got 113,515 views and 4,555 public shares (40.1 per 1,000; our median 14.0). Checking its transcript showed it is a different script from the 17 Jul reel-length reel; it only reuses that reel's caption (worth fixing on Instagram).

## 2. Scripts

| Draft | Pattern | Words | Time at 186 wpm | check_script.py | 24-point card |
|---|---|---|---|---|---|
| `channels/kallaway/scripts/reels/Sends_vs_Likes_KR1_reel_TEST.md` | KR1 Breakdown (recommended) | 197 | 64 s | clean | 22 |
| `channels/kallaway/scripts/reels/Sends_vs_Likes_KR7_reel_TEST.md` | KR7 Myth flip (alternative) | KR7_WORDS | KR7_SECS | clean | 21 |

**Cold read misses (fixed in the drafts):** neither close had a real comment ask (I had scored item 16 as passed); KR7 came out at 156 words (87% of 180); KR1 had no coined name said aloud ("forward test" added).

## 3. Skill fixes from this run

| Miss | Fix | Where |
|---|---|---|
| Reel beats were never checked against the brief's word budget (a 96-word beat against 70 passed unseen) | the checker now applies the brief's per-beat budgets to a reel when the brief itself is a reel brief | `tools/skill_kit/check_script.py` and all 4 script skills (identical copies) |
| Closes without a comment ask passed | the checker warns when the last beat has no comment ask (scorecard item 16) | same |
| Compound claims hid a single-source half | E11 + question 13: one claim id = one fact | `kallaway-research/references/error_catalogue.md`, `SKILL.md` L5 |
| Scope drift ("Reels list", "slightly", Meta-wide vs Instagram) | E12 + question 14 | same |
| Metric names (public shares vs sends; ratio vs count) | E13 + question 15 | same |
| One upstream counted as several sources | E14; protocol line; shared `research_guard.py` help text | `dossier_and_protocol.md`, `tools/skill_kit/research_guard.py` and all 4 research skills |
| New myths found | 4 DO NOT SAY lines (sends beat likes; 2021 shares; shares = sends; one score) | `dossier_and_protocol.md` section 5 |

The other channels' example scripts give the same checker output before and after the fix (checked by running the old and new copies).

## 4. Still open (honest gaps)
- No public per-reel send counts for other creators; proof beats use Instagram's own documents and our own reel on screen.
- The sign-off line for our channel is a slot: the user picks one and it stays the same in every reel.
- KR7 is checked on total length only, because the brief carries word budgets for the recommended pattern (KR1) only.
