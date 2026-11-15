# 22 Live Claude Code run on 1.0.2 (15 Nov 2026)

The user asked for one live check run in Claude Code on the current version, with no changes to the skill. Four agents ran one at a time: run, check, fix and confirm. The main session then made the last fixes.

## The run (`18_live_code_run_report.json`)

- **Setup:** mode CODE_LIVE, Job A, run date 15 Nov 2026. Every A1 to A14 step ran.
- **Ideas:** 25 raw ideas; 10 carried into `candidates.json`, each with `value.stage`.
- **Signals:**
  - Google Trends (India, Tamil Nadu);
  - 8 Google News feeds;
  - Wikipedia curves for 5 articles;
  - 509 fresh YouTube viewer comments from 12 recent videos of NukeIt and 7 Tamil channels;
  - Reddit, 2 of 4 feeds before an HTTP 429 (the web-search fallback then found no threads);
  - Instagram skipped (paid Apify, not okayed).
- **Saturation:** real Tamil YouTube counts from `youtube_supply.py` for the best 6 long ideas. That used the 12-request daily cap, so the 2 Shorts stayed NOT CHECKED.
- **Scoring:** `score_topics.py` with the Opus 5.5 scorer offsets exited 0, with no `check:` lines.
- **GO checks:** the GO pick's headline number got 3 checks, with the RBI minutes read as the primary source.

## Check, fix and confirm

- **Check (`19_live_code_run_check.json`): fail, on 5 medium issues.** The GO pick's facts were right. The 5 issues:
  - a Short said the Surf Excel price rose "after Diwali", but no source dates it, and one source shows it a month before;
  - the Reddit web-search fallback was required but skipped;
  - the Black Friday Short repeated our own Shorts without saying so;
  - so did the petrol idea;
  - the GO pick's "fresh comments" demand proof was keyword noise.

  It also found 9 low issues (wording, source titles, plain words, page length on a 360 px screen).
- **Fix (`20_live_code_run_fix.md`):** all 5 medium issues were confirmed and fixed in `candidates.json`, then rescored. The Black Friday Short dropped as a repeat, and the GO pick's demand went from 2 to 1 (still GO). Most low issues were fixed too.
- **Confirm (`21_live_code_run_confirm.json`):** the 5 fixes held. It found one more medium issue of the same kind (the Surf Excel Short's "fresh comments" proof was a joke about silver prices) and 4 low ones.
- **Main session, last fixes:**
  - the Surf Excel Short's demand went to 1;
  - the GO card's FD line now says "slow to raise FD rates", which the source supports;
  - its Careful line now cites the current rule [S23] and says the draft would widen it;
  - the monsoon figure was taken out of a Reddit source title;
  - one line was trimmed so the page fits 3.00 phone screens at 375 px (3.16 at 360 px).

  The final rescore exited 0. The page has no dashes or emojis, and all 40 sources sit at the end.

## Result

| Card | Verdict | Why |
|---|---|---|
| Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow | **GO**, publish by 2 Dec (RBI decides on 4 Dec) | Passes every step: the RBI minutes were read, the 5.50% repo hike of 7 Oct 2026 has 3 checks, and the angle is clearly new on a saturated topic. P 62 |
| TASMAC Is NOT Just a Liquor Shop. It's a ₹50,845 Crore Tax Machine | MAYBE | Highest P (71), but the state's policy note (a PDF) is not read yet |
| Your Water Can Is NOT Just Water. Who Earns From Chennai's Thirst? | MAYBE | P 69; Metrowater's own charges are not read yet |
| Short: Surf Excel ₹235 to ₹245. Why Brands Raise Prices in Small Steps | MAYBE | Supply not checked (the YouTube daily cap was used) |
| Below the page limit | MAYBE | Petrol (the only World to Tamil pass), Sabarimala, rice |
| Dropped | | Black Friday (repeat of our Shorts), Ramayana (tracker figures only, and it repeats our ticket split), GTA 6 (repeat) |

## What this run shows

- **The Claude Code version works end to end on 1.0.2.** It gave a real GO, with live YouTube counts, fresh comments and measured trend curves.
- **The skill's own checks worked:** the G3 cap kept unread-primary ideas at MAYBE, `value.stage` was set on every idea, and the scorer offsets were applied.
- **The independent check still found real problems the run missed:** a date the source did not support, demand evidence that was keyword noise, and repeats of our own Shorts. So the 3 checks per GO and an outside check before scripting are still worth doing.
- **Note for the team:** today's GO (loan rate versus FD) and the 14 Nov bank-insurance pick are both bank stories. Make at most one of them soon.
