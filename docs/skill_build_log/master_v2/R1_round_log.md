# Master build v2, round 1 (5 Nov 2026): transcript check and script-pattern decode

User request (5 Nov 2026): redo the whole process 5 times (transcripts, decode, build, check), one agent only; every channel's script skill must hold all its structure patterns (chapter-wise, whole story, non-linear and so on) with detailed writing instructions; research must output an HTML or PDF brief; skills must be self-sufficient; one zip of all skills in GitHub and in chat.

## 1. Transcript layer check (script: `corpus.py`, index: `corpus_index.json`)

| Channel | Videos | With text | Words | Notes |
|---|---|---|---|---|
| NukeIt long-form | 13 | 12 | 12,776 | Y2C-jaKBiFU is a game quiz with no speech. 6 transcripts are Gemini SRT copies (cleaned on load). |
| NukeIt reels | 68 | 68 | 8,723 (median 131 a reel, 2.64 words a second) | From the sister repo; each file holds a plain and a timestamped copy: only the timestamped copy is used. 4 reels are music-heavy (under 1 word a second). 235 [unclear] marks. |
| Epaphra | 41 | 41 | 121,721 | 1,560 [unclear] or [?] marks (1.3%). |
| Think School | 199 | 199 | 677,368 | #164 still missing (age-restricted). Auto-captions; older ones have no punctuation. No view counts (YouTube is blocked in this cloud session). |

**Correction (master round 4):** the word counts above counted timestamp tokens and [?] marks for the subtitle-based corpora. On spoken words only: NukeIt long-form 11,310 words (median 949 a video, 152 a minute); NukeIt reels 7,436 (median 107 a reel, 140 a minute); Epaphra 108,150 (median 2,649, 163 a minute); Think School 675,864 (173 a minute). See `R4_round_log.md` F2.

## 2. Decode method
- NukeIt: all 12 long-form transcripts and all 68 reels re-read in full.
- Epaphra: a structure skeleton of every video read (opening 140 words, every signpost line with its timestamp, closing lines).
- Think School: per-video structure signals computed from the transcript (year order and back-jumps, numbering density, clip open, first question-stack position, lessons ending) read beside each video's structure note; #001 and #073 re-read in full to confirm beat positions.
- Labels: `pattern_labels.py` (one label per video; repost groups counted once).

## 3. Result: patterns per channel
- NukeIt reels (68): 15 labels, 13 written up (R1 to R13). Best by unique-script median: guess-ladder skit 120,500 (4 scripts), chant interrogation 167,000 (1), self-check 131,000 (1), loophole explainer 59,000 (4), paradox comparison 57,550 (2). Weakest: long-form teaser cuts 13,500 (7), business-model walks.
- NukeIt long-form (12): 11 labels, 10 written up (L1 to L10). System X-ray with a held-back reveal (IPL) 324,218 is the top.
- Epaphra (41): 13 patterns (P1 to P13). Whodunit 429,791 median (2), question-experiment-double-reversal 314,598 (2), documentary 263,819 (5), civic money trail 163,754 (12, the largest group), primer 51,785 (avoid).
- Think School (199): 13 patterns (T1 to T13) with measured fingerprints; most used: in-medias-res chronicle (28), framework X-ray (20), debate (19), crisis explainer (18).

## 4. Built
- `.claude/skills/nukeit-script/references/script_patterns.md`
- `.claude/skills/epaphra-script/references/script_patterns.md`
- `.claude/skills/thinkschool-script/references/script_patterns.md`
- P1 in each script SKILL.md now starts with "pick the pattern first"; the reference lists name the new file.

## 5. Check
- Two Think School labels from title rules were wrong and fixed by hand (#023 Amex is a chronicle; #130 Russia is a numbered diagnosis).
- Full re-reads of #001 and #073 matched their labels and gave the beat positions used in T1 and T2.
- Repost noise handled: NukeIt reel medians now count each script once at its best version (the bank 3% script was posted 5 times: 3.3K to 167K).

## 6. Carried to round 2
- Storytelling craft: how each channel tells a story inside these patterns (openings, suspense, reveals, callbacks, dialogue).
