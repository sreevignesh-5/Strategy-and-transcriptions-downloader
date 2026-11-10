# Evidence rules: how a 50-year strategist separates proof from guessing

Read this before Step 2 (baseline) and again before you write any "why it worked" line. Every rule here came from a real mistake or correction in the NukeIt, Epaphra or Think School work (`docs/strategy_brain_framework.md` sections 2 and 3 hold the original with more examples).

## Contents
1. Tags and grades
2. Data levels (L0 to L5)
3. The 15 ground rules
4. Derived metrics (compute for every video)
5. The noise floor
6. Sample size and correlation wording
7. Confounds checklist
8. The tier rule (hit, average, miss)
9. Snapshot hygiene
10. Transcript quality rules
11. Quote and copying policy
12. Verdicts for the channel's own claims
13. How to word a finding
14. Red flags of shallow analysis
15. Number guardrails from the skill test runs (put them in every research skill you build)
16. Hard research rules: the 60 to 120 minute clock and 3 to 5 checks per claim (put them in every research skill you build)

---

## 1. Tags and grades

**Every claim carries one tag:**
| Tag | Means | Example |
|---|---|---|
| **E** evidence | A count, a timestamp, a line or a number in a repo file | "Hits median 181 words in the first 60 s vs 160 for misses (E, n=10 vs 10)" |
| **I** inference | Our reading of the evidence. It can be wrong | "The low like rate means the video travelled past the fans (I)" |
| **X** external | A fact from outside the repo (web, platform knowledge). Needs a URL and a date | "PRS India dates the budget to 14 Mar 2026 (X, prsindia.org, checked 4 Nov 2026)" |

**Every finding carries one grade:**
| Grade | Rule |
|---|---|
| **A** strong | 2 or more independent signals agree, groups of 6 or more, gap well above the noise floor, holds inside one era |
| **B** likely | One clear signal with a plausible mechanism, or a strong pattern in small groups |
| **C** hypothesis | A single case, or a mechanism with no performance test. Worth testing, not betting on |

**Every tactic carries one replication tag:** **R** replicable by anyone, **A** adapt (needs our own version, for example a second voice with chemistry), **P** personality or access dependent (cannot copy: a founder's career, HQ access, a famous guest). P items never go in a "copy this" list.

## 2. Data levels (L0 to L5)

State the level at the top of every output ("This decode is L2: no thumbnails, no retention data").

| Level | What you have | What it unlocks | Lenses you must grey out |
|---|---|---|---|
| **L0** | Transcripts only | Hook, structure, devices, language, persona, research style, CTA, sponsor reads, density, pacing proxies | Every performance claim (no "worked", no "hit"). Lenses 6 to 8 medians, 11, 23 to 28 |
| **L1** | + titles, upload dates and times, views, durations | Hit vs miss, pillars, cadence, peg timing, title formulas, eras | 23 (no likes or comments), 24 satisfaction proxy |
| **L2** | + likes, comments, descriptions, tags, chapters, subscribers | Engagement rates, CTA effects, sponsor disclosure, links, chapters | thumbnails, comment text |
| **L3** | + Shorts, reels, podcast data for the same channel | Format portfolio, cross-format feeding, platform differences | |
| **L4** | + comment text, thumbnails, community posts | What viewers actually react to, thumbnail grammar, objections | |
| **L5** | + YouTube Studio (only if the creator shares it) | Real CTR, average view duration, retention curves, traffic sources | |

**The L0 rule:** the user's ask is "what worked and what people are willing to watch". That needs performance data. If you only have transcripts, get L1 metadata first with yt-dlp (free, nothing is downloaded, see `pipeline.md` S1). Only if that fails, decode at L0 and say on the first line: "No view data, so this decode says what the channel does, not what works."

## 3. The 15 ground rules

1. **Tag every claim E, I or X.** No untagged claims in the final output.
2. **Always say "compared to what".** A number alone means nothing. Give the baseline: channel median, era median, quartile, or the video's neighbours.
3. **Medians and quartiles, never means.** One viral video breaks a mean. E: NukeIt's top 2 reels are 57.5% of all 68 reels' views.
4. **Respect the noise floor** (section 5). Ignore gaps smaller than it. E: identical NukeIt reposts swung 2.2x to 5.6x, so only 10x gaps were called strong.
5. **Collapse duplicates before counting.** Count each repost group once, its best version. E: NukeIt's "follow-ask penalty" (8.2K vs 16.5K) vanished after collapsing (23.9K vs 18.4K).
6. **Normalise for age.** Use views per day, the era median and a **provisional** tag for anything under about 30 days old.
7. **Split by era.** Channels change. E: Epaphra's "short videos underperform" was mostly an era effect (the old videos were the short ones). Re-test every pattern inside one era.
8. **Small groups give direction, not law.** Say the group size every time. Under 5 per group, say "anecdote".
9. **Correlation is not causation, and order is unknown unless dated.** E: 12 of NukeIt's 13 long-form videos have a same-topic Short, but which came first is unknown, so "he tests in Shorts first" is not a fact.
10. **Transcript quality limits what you can claim** (section 10).
11. **Watch for silent metadata changes.** E: Epaphra's trw_V6MEDuA carried two titles at the same view count. Check the title is current.
12. **Recalculate every number the creator says.** Report rounding as craft and gaps as risk.
13. **Separate reach from engagement.** A video can lose on views and win on comments. Never call a video a flop without naming the metric.
14. **Say what is unknown.** Thumbnails, CTR, retention, traffic sources, ad spend, the founder's plans: list them as gaps. E: NukeIt's omni-bus topic scored 38/40 and was still wrong, because the founder had used it as his own example.
15. **The honest-confidence rule.** Never "100% sure". Every recommendation says which part is evidence (the pattern) and which part is judgment (the pick), and where it is weak.

## 4. Derived metrics (compute for every video)

`scripts/measure.py baseline` computes the first nine. The rest come from the cards.

| Metric | Formula | Why | Trap |
|---|---|---|---|
| x median | views / channel median (same format) | Fair hit measure | Mixing formats |
| Era multiple | views / median of the same year | Removes channel growth | Years with n under 5 |
| **Neighbour outlier ratio** | views / median of the 5 uploads before and 5 after (same format) | Was it a hit *for its time*? Above about 2x = true outlier | Ends of the list have fewer neighbours |
| Rank, tier | rank out of N; tier by section 8 | Easy to read | |
| Age, views per day | snapshot date minus upload date; views / age | Rough velocity | Unfair to old videos (views slow down) |
| Provisional | age under 30 days | Do not tier it as a miss | |
| Like rate | likes / views | Satisfaction, core-fan share | Low on hits that travel past fans |
| Comment rate, comments per 1K | comments / views (x 1,000) | Debate and participation | Raw comment counts mostly track reach |
| Top-2 share | views of top 2 / all views | Shows outlier dominance | |
| Words per minute | clean words / minutes | Pace | Clips and unclear lines lower it |
| Numbers per minute | numerals and number words / minutes | Density | "16,660 crore" is one number |
| Time to topic, stake, first number, promise, first payoff | timestamps | Hook speed | |
| Payoff position | time of core answer / runtime | Where the answer lands | |
| Longest stretch with no knot | max seconds between questions or turn phrases | Sag detector | |
| Re-hook interval | median seconds between turn phrases | Pacing | Seed phrase lists miss some turns |
| English-root share | English-root words / clean words | Language mix | Rough, plus or minus 10 points |
| You vs we ratio | you-words / we-words | Preacher vs companion | Era-dependent (Epaphra flipped inside 2026) |

## 5. The noise floor

The noise floor is how much views jump when nothing changes, like the weather. Measure it before you trust any gap.

**How to measure it (use the first one the data allows):**
1. **Repost pairs:** the same script posted twice. Ratio of the two views. E: NukeIt 2.2x to 5.6x.
2. **Same script, two platforms:** (Short vs reel). E: NukeIt Campa 775K Short vs 38K reel (platform effect, not noise; report separately).
3. **Neighbour spread:** the middle half of neighbour outlier ratios (`measure.py baseline` prints it). E: Epaphra 0.61 to 1.50, so a video at 1.3x its neighbours is normal variation.
4. **Era spread:** Q3 / Q1 inside one year.

**If you cannot measure it:** treat gaps under about 1.5x between small groups as direction only (the Epaphra default), and gaps under 2x as weak unless both groups have 6 or more videos.

**How to word it:** "1.3x, inside the noise (neighbour spread 0.61 to 1.50): not proof."

## 6. Sample size and correlation wording

| Group size | Say |
|---|---|
| 1 | "one case (anecdote)" |
| 2 to 4 | "anecdote, n=3" |
| 5 to 9 | "direction, n=7" |
| 10 or more per side, above the noise floor, holds inside one era | "pattern" (can be grade A) |

**Spearman rho** (from `measure.py corr`): a score from -1 to +1 that says if two things rise together. Under n=20 or |rho| under 0.3: direction only (C). n of 20 or more and |rho| of 0.3 or more: B at best. Never A from one correlation.

**With 30 videos,** each quartile holds about 7 or 8 videos. Most findings will be B or C. Say so plainly. That is honest, not weak.

**Many tests, few videos (the lottery trap).** If you compare hits and misses on 30 card fields, about 1 or 2 will show a "big" gap by pure luck, even if nothing matters. So:
- Say how many fields you tested ("we looked at 28 features; 4 showed gaps above the noise").
- A pattern from contrast mining is C until it has 5 or more videos per side, a gap above the noise floor, a mechanism you can state, and a second signal (another metric, inside another era, a same-script test, or an independent channel showing the same thing).
- Prefer patterns you expected before looking (from the framework or another channel) over patterns found by scanning; label scanned finds "found by scanning".

## 7. Confounds checklist (run for every A or B finding)

| Confound | Test |
|---|---|
| Era | Does the gap hold inside one year? |
| Age | Are any videos under 30 days old? Use views per day or tag provisional |
| Reposts | Collapse repost groups first |
| Peg | Was the hit riding a big news week? Compare pegged vs timeless separately |
| Collab or guest | Did a guest bring their own audience? |
| Paid promotion | A sudden like-rate break (E: Epaphra from 25 Aug 2026: 0.59% to 2.20% vs 2.35% to 6.57% before) hints at ads or cold traffic. Judge likes inside the cohort |
| Title or thumbnail change | Two titles for one id? |
| Sponsor | Does the sponsored group differ in topic? |
| Crowding | Several big uploads close together, or the same peg covered by everyone |
| Format and length | Do not compare a 5-minute and a 30-minute video on raw views |
| Transcript gaps | Is the pattern based on a section that is mostly `[unclear]`? |
| One outlier | Does the pattern survive if you drop the top video? |

## 8. The tier rule (hit, average, miss)

- **One tier rule for the whole decode.** Batch cards often drift (Epaphra's 9 batches used 5 different rules; the master decode had to unify them).
- Default: **hit** = top quartile of views inside the format, **miss** = bottom quartile, **average** = the middle half. Cut-offs from `measure.py baseline`.
- **Small sets (under 12 videos):** use the top 3 and bottom 3 and call every contrast "anecdote".
- **Provisional videos** (under 30 days) are never tiered as misses. Tag them "provisional".
- **Repost groups:** tier the best version only.
- Report the cut-offs at the top of the decode (E: Epaphra hit = 283,029 or more, miss = 96,072 or fewer).

## 9. Snapshot hygiene

- Record the snapshot date for every number. Views keep changing.
- Record the time zone. Upload time in IST = UTC + 5:30 (`--tz +05:30`).
- Keep raw files untouched. Scripts go in `channels/<ch>/research/analysis_scripts/`, so any number can be re-run.
- New metadata pulls get a new dated file (`video_meta_<YYYY-MM-DD>.json`); never overwrite an old snapshot.

## 10. Transcript quality rules

- Report the `[unclear]` share per file (`measure.py transcripts` flags files over 15%). In a file with a big unclear middle, do not decode the middle; say so.
- Never quote a line marked `[unclear]`. Treat numbers marked `[?]` as uncertain; never build a rule on them.
- Auto-captions mishear numbers and names. Write "possible caption error", not "channel error", until the audio or a second source confirms it.
- Whisper sometimes translates instead of transcribing (stilted full English where the speaker used another language). Those lines are not the speaker's words: do not quote them as such.
- Some timestamps run long (E: Gemini copies of NukeIt files about 5% long): mark them "~".
- Captions with no timestamps: use positions as % of the transcript (`[~35%]`).

## 11. Quote and copying policy

- Quotes from transcripts: **under 15 words** (under 10 in forensics cards), with `[m:ss]` or `[~N%]`, and the video id.
- Never copy whole lines, paragraphs or scripts into a new script. Copy structure, craft, rhythm, kinds of analogies and short connector phrases (1 to 4 words, listed as vocabulary).
- Never reproduce song lyrics. Name the song only.
- Our scripts carry our own channel identity, never the studied creator's name, sign-off or branding.

## 12. Verdicts for the channel's own claims (used in S4 verification)

| Verdict | Meaning |
|---|---|
| CORRECT | Matches the original source for the video's date |
| OUTDATED | True once, stale on the video's date or now |
| WRONG | The original source says something else |
| STRETCHED | A real number used to claim more than it proves (correlation as cause, one study as consensus, projection as fact, cherry-picked year) |
| MIXED DEFINITIONS | Two numbers with different definitions compared as if the same |
| UNSOURCEABLE | No original source found after an honest search |
| CAPTION ERROR | The channel was probably right; the transcript misheard |

Be fair: a simplification for a general audience is not an error unless it changes the meaning. Say when the channel was right.

## 13. How to word a finding

- **Evidence:** "The data shows X (E, n=9 vs 9, 227K vs 136K median, holds inside 2026, grade A)."
- **Inference:** "We think X because Y (I, grade C). Test: Z."
- **Unknown:** "We do not know X. Data that would settle it: Y."
- **Recommendation:** "Do X. Evidence: the pattern (E, grade B). Judgment: this specific pick (I). Weak spot: n=4."

## 14. Red flags of shallow analysis (if you see one, redo that part)

1. A claim with no number and no quote.
2. A number with no baseline.
3. Means instead of medians, or totals driven by one outlier.
4. A "pattern" from under 5 videos with no "anecdote" label.
5. A gap inside the noise floor treated as proof.
6. Reposts counted as separate evidence.
7. Old and new videos compared on raw views.
8. Correlation sold as causation, or order assumed without dates.
9. Invented thumbnails, CTR, retention or traffic sources.
10. Quoting `[unclear]` lines or trusting `[?]` numbers.
11. "Engaging", "well-researched", "emotional", "high quality" with nothing checkable behind it.
12. Persuasion principles named from a textbook with no transcript line.
13. A catchphrase called the reason for a hit, without checking that misses use it too.
14. Topic and angle confused ("gold" is a topic, not a strategy).
15. Only hits analysed. Every lesson needs a miss that lacks it.
16. One format analysed and called "the channel".
17. Posting-time advice from a handful of videos.
18. A recommendation with no evidence-vs-judgment note.
19. P items in the "copy this" list.
20. The creator's numbers repeated without recalculation.
21. Transcript quality ignored.
22. Metadata changes ignored.
23. A beat map with no timestamps.
24. An emotion map with no beats.
25. A script skill with no word budgets, templates or worked example.
26. A research skill with no hard filters (the omni-bus mistake repeats).
27. Jargon left unexplained, or dashes and emojis in user-facing text.
28. No gaps list.
29. No risk section.
30. Only one round of review.
31. No end-to-end test run of the finished skills on a fresh topic.

## 15. Number guardrails from the skill test runs (5 Nov 2026)

Learned by running all three channels' research and script skills end to end on fresh topics (`docs/skill_build_log/test_runs.md`). Copy them into every research skill's error catalogue and every script skill's fact gate.

| Trap | Real case (E) | Guardrail |
|---|---|---|
| Standalone vs consolidated | CSK FY26 revenue reported as ₹636.5 crore and ₹697.14 crore | Say which accounts; never compare across them |
| Fiscal year vs the event it pays for | CSK's FY26 central-rights fall paid for IPL 2025, not the 2026 season | Map every fiscal-year number to its event before any "because" |
| Contrast pair from two periods | "₹4 crore for 2.2 crore viewers" paired a 2024 fee with a 2023 peak | Both sides from one period, or say both dates |
| Part-year vs full-year | ₹1,545.14 crore (326 days) vs ₹1,730 crore (a year): the same cost | Pro-rate before comparing |
| Regulator's rate vs what people pay | TN tariff ₹4.95 vs ₹4.70 paid after subsidy | Name the table every rate comes from |
| Disputed table | three sources, three slab rates | Rebuild it and check it against real bills printed by independent outlets |
| One count, two labels | 3.7 lakh "flagged connections" called "complaints" | Use the counting body's label |
| Institution total split per family | ₹2.47 lakh crore power debt as "₹1 lakh per family" | Do not turn an institution's total into a household bill |
| Reported vs lease-adjusted | PVR INOX EBITDA margin 33.6% vs 14.0% | Say the basis (Ind AS 116 / IFRS 16) |
| KPI vs revenue; visits vs people | ATP ₹273 includes GST; 36.6 million admits are visits | Never sum a KPI with a revenue line; say "visits" |
| Ratios that do not reconcile | deck percentages exceed expenses by ₹21.9 crore | Use company totals for the bottom line; say the gap |
| Headlines vs filings | FY26 profit reported as ₹332.8 and ₹386.8 crore | Totals from the filing only |
| Charts in text extraction | a donut's labels lost in text | Render the page as an image and read it |
| Pages that cannot be opened | blocked network in a cloud session | A search-page read is PARTLY unless two outlets agree or it reproduces from a Tier 1 table; list what to open before recording |
| Draft-stage slips | ₹62 written for ₹67; unranked superlative; a number not in the ledger | Write per-unit walks as a table first; the fact trace pass is never skipped |
| Script length | a 15 to 17 minute target drafted at 9.4 minutes | Count narrated words in the self-score; add evidence, never padding; state the real length |

## 16. Hard research rules (user rule, 5 Nov 2026; put them in every research skill you build)

The user does research in Claude Code and wants depth enforced, not hoped for.

| Rule | What it means | How the code enforces it |
|---|---|---|
| The clock | Deep Research runs 60 to 120 minutes, set by type and category: reel 60 (heavy 75); long-form up to 8 min 75 (90), 8 to 12 min 90 (105), 12 to 16 min 105 (120), over 16 min 120. Heavy: finance, policy, law, health, science, geopolitics, history, crime, filings. Cap 120. Spare time goes to more checks; never idle or pad. | `scripts/research_guard.py start` writes `research_log.json`; `finish` refuses before the minimum; `make_brief.py` shows a GAP without a finished clock |
| 3 to 5 checks | Every claim: 3 independent agreeing sources (syndicated copies count once). Load-bearing numbers (hook, title, payoff, verdict, toy-model inputs): 5, including the opened original | each check logged in the claim's `checks` list (`research_guard.py check`); `make_brief.py` and `check_script.py` count them |
| Search until clear | A disagreeing check means more sources; the original document decides (`resolve`) | an unresolved disagreement blocks the claim |
| Eliminate | Wrong, or still not clear at the end of the clock: ELIMINATED, never in the brief or the script; listed in the brief's Eliminated section | citing an eliminated or unverified claim is a GAP in the brief and an ERROR in the script check |
| Real work only | The clock counts worked minutes: a gap between two logged actions counts at most 6 minutes, so waiting or sleeping never passes it. After a HOLD, do the printed DO NOW list at once (more checks, originals, conflicts, stories, other side); never wait, sleep or end the turn; at least half of the logged actions are real checks | `research_guard.py` computes worked minutes from the timestamps of every check, note and layer; `finish` and `make_brief.py` refuse below the minimum or when notes outnumber checks |
| Only VERIFIED on air | PARTLY, UNVERIFIED and FAILED are working notes only. Statements and estimates are verified as what they are ("X said", "the report estimates") | the same checks |

Copy `research_guard.py`, `make_brief.py` and `check_script.py` from any finished channel skill: they are channel-neutral.

