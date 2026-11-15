# 14 Version 1.0.1: fixes, four reviews and the claude.ai retest (15 Nov 2026)

The user said "Yes, fix and re-upload" after the first claude.ai test (`09_claude_ai_test.md`).

## What we fixed

1. **A deal's stage (the medium problem).** The first test wrote "James Murdoch's Firm Now Owns Most of A2B" for a deal that was only agreed.
   - Every idea in `candidates.json` now sets `value.stage`. It is "not a deal" for most ideas. For a deal it is the stage the newest dated source gives: talks, announced, agreed, approved or closed. For a rule it is proposed or in force. A missing or unknown stage is refused.
   - On a deal stage short of closed, `score_topics.py` checks our words in three tiers:
     - Tier 1: phrases that are almost never honest before a close, such as "now owns", "takes control", "new owner", "after Murdoch's takeover" and the Tanglish ones.
     - Tier 2: headline verbs such as "acquires", "grabs", "sold for" and "is now Murdoch's", in the title and card lines.
     - Tier 3: plain verbs such as "owns", "buys", "bought" and "paid", in the title and card lines, unless the line says the deal is still going ("is selling", "will", "agreed to").
     - Anything softer prints a `check:` line and is never blocked.
   - "closed" needs Careful to cite a source from the list.
   - When an idea marked "not a deal" reads like a company deal, the code prints a `check:` line.
   - Docs changed: SKILL.md rule 14, A10, A11 and A14; `plain_words.md` section 2b (a table by stage); `candidates_schema.md`; and eval case 11.
2. **Scorer offsets in Chat.** The Claude Opus 5.5 offsets now ship inside the skill as `model/scorer_offsets.json`, and A11 says which file to use. For the record, the earlier report overstated this: these offsets move P by about 0 points (`model_card.md` section 3). The gain is that Chat pages and log rows sit on the calibrated scale and are no longer marked "rough".
3. **Source labels.** "File in our repo:" now appears only for real paths. Notes read "Note:", and a bare "www." address becomes a link.
4. **Reply length.** Five lines of one sentence each, about 80 words, then at most one decision line and one log line.
5. **Dates.** A news page's "Updated on" or "Published" date is used, and "undated" only when the page shows none.
6. **Also:**
   - every inline `[S#]` must exist in the sources list;
   - malformed files never crash the checks;
   - the version is 1.0.1 everywhere;
   - `selftest.py` has 144 checks, all passing.

## The four reviews (one at a time)

| File | Review | Verdict | What it changed |
|---|---|---|---|
| `10_review_v101_code.json` | Code and attack tests on the first fix | fail | A check on every title blocked 13 of 27 normal titles ("How Reels Took Over Tamil Cinema"); any "closed" in Careful unlocked it; common overclaims ("Acquires") were missed |
| `11_review_v101_requirements.json` | Does it fix the test's problems; docs and zip | pass with low issues | Same false blocks; reply-length texts disagreed; no eval for the overclaim |
| `12_confirm_v101.json` | Confirmation of the second design (check only ideas that name a deal) | fail | A deal idea whose words did not match the list still let the exact claude.ai title through; close variants on "agreed" passed |
| `13_confirm2_v101.json` | Confirmation of the third design (stage required) | fail | 31 catchy overclaims still passed, some honest lines were blocked, and the check line had a regex bug. This led to the three tiers |

After `13`, the final design passed all of that review's probe cases:
- 20 honest ideas;
- 31 catchy overclaims;
- 10 everyday phrases that must stay quiet;
- 12 deal pegs that must fire.

The only lines still allowed are the who-profits, fit and driver-why lines in the Details box, which print a `check:` line by design. The probe's cases are now in `selftest.py`.

**Honest limit:** no word list catches every phrasing. The real fix is the required stage, which makes Claude decide it for every idea. The word checks are a backstop.

**The real runs did not change.** The 14 Nov run and the bundled example gained `value.stage`: A2B is "agreed", and everything else is "not a deal". Both rescore with the same verdicts, the same scores and byte-identical pages.

## claude.ai retest (15 Nov 2026)

- **Upload.** The first upload and the first test chat had disappeared from the user's account by the time we came back. We did not remove them, and the published test page stayed. So 1.0.1 was uploaded as a new skill: 37 files, switched on, private (not published to the organisation).
- **Prompt.** Eval case 11, in the user's style: "A2B-va James Murdoch-oda Bodhi Tree vaangidichaam. Is this a good NukeIt topic?"
- **Result, in about 5 minutes (10 commands and web search):**
  - The title was "Murdoch's Son's Firm Is Taking Control of A2B. Why Pay ₹1,600 Crore? | In Tamil", which matches the agreed stage.
  - Careful: "The deal is agreed, not closed; we check it has closed before we publish [4]."
  - The reply corrected the question's own word: the deal "hasn't closed yet, so it's 'vaanga pogudhu', not 'vaangiduchu'".
  - The Step 7 label no longer says "no scorer calibration", so the bundled offsets were used.
  - Verdict: MAYBE, because Tamil YouTube supply is not checked in Chat and the joint statement is not read. P was 61.
  - It also warned about an old false claim that a Muslim group had bought A2B, and said to keep to the joint statement's words.
- **Not perfect:**
  - The reply was about 190 words. The 5-line rule is written for Job A (find topics), not for Job B (score one topic).
  - We did not open the run's `candidates.json` to read the `value.stage` value itself. The scorer refuses a missing stage, so one was set, and the wording on the page is the agreed-stage wording.

## Still open

- A Job A run (find topics) on 1.0.1 inside claude.ai. The first test was a Job A run on 1.0.0.
- A real Python 3.11 run (claude.ai used 3.12.3) and `--pdf`.
- Instagram, which needs paid Apify.
- The 6 older skills in the master zip that break the upload rules (the user's call).
