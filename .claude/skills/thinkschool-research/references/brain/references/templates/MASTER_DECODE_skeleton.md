# <Channel> (<handle>): master strategy decode

**What this is.** One file that pulls together every strategy card (<N> videos), the forensics cards, the web verification and the counts. It answers, lens by lens: who the channel is for, how it picks topics and knows they will work, when it posts and why, the angle formula, the research method and its errors, the script blueprint (beat by beat, with seconds and word counts), hooks, retention, voice, CTAs and sponsors, what makes a hit or a miss, what can be copied, and the rules that matter most.

**Written:** <date>. Analysis only. Input for the <channel> mission page, research skill and script skill.

---

## 0. Read me first

### 0.1 Sources (all read in full)
- `research/strategy_decode/cards/batch_01.md` to `batch_<NN>.md` (<N> strategy cards).
- `research/skill_decode/forensics_*.md` (<N> forensics cards) and `verification_and_atlas.md` (<n> claims checked).
- `research/strategy_decode/baseline.md`, `per_video.tsv`, `counts.tsv`, `timing_markers.tsv` (made with `measure.py`, copied to `research/analysis_scripts/`).

### 0.2 Data level
**L<x>.** We have <...>. We do not have <thumbnails, CTR, retention, traffic sources, comment text, ...>. Every "why it worked" line is an inference unless it is a count.

### 0.3 Tags
E evidence, I inference, X external. Grades A, B, C. R, A, P replication tags. (`evidence_rules.md`)

### 0.4 One tier rule for the whole file
- Hit = top quartile (<Q3> views or more), <n> videos. Miss = bottom quartile (<Q1> or fewer), <n> videos. Average = the rest. Provisional (under 30 days): <ids>.
| Hits | Views | x median | Misses | Views | x median |
|---|---|---|---|---|---|

### 0.5 Traps in the numbers (read before trusting any metric)
- <era effect, like-rate break, repost groups, outlier share, translated lines, ...>

### 0.6 Quote policy
Short quotes only (under 15 words) with [m:ss] and the video id. Never [unclear]. [?] numbers are uncertain. Exact wording lives in `transcripts/<folder>/<id>.txt`.

---

## 1. The answer: what worked, and what people are willing to watch

**In one line:** <channel> wins when <...>.

**What people are willing to watch** (topic jobs or pillars, per typical video)
| Topic job or pillar | Median views | vs channel median | n | Best example | Grade |
|---|---|---|---|---|---|

**What worked** (craft patterns, hits vs misses)
| Pattern | Hits with it | Misses with it | Median with vs without | n | Holds in one era? | Grade |
|---|---|---|---|---|---|---|

**What people skip** (flop patterns)
- <pattern, numbers, n, grade>

**Why we think it works** (I, each with the test that would prove it)
- <...>

**Copy, adapt, cannot copy:** R <...>; A <...>; P <...>.

**What we do not know:** <gaps, with the data that would close each>.

**So what do we do?** 1. <...> 2. <...> 3. <...>

**The formula** (testable, each step checkable on paper)
1. Topic: <...> 2. Hook: <...> 3. Flip: <...> 4. Proof: <...> 5. Shape: <...> 6. Close: <...>

---

## 2. Baselines (the "compared to what")
| Metric | Value | Source |
|---|---|---|
| Median views (format) | | baseline.md |
| Q1 / Q3 | | |
| Median like rate / comment rate | | |
| Median length, clean words, words a minute, numbers a minute | | counts.tsv |
| Era medians | | |
| Upload weekday and hour | | |
| Subscribers (date) | | |
| Noise floor | <how measured, value> | |

---

## 3. Layer A: market
### Lens 1. Audience and job-to-be-done
### Lens 2. Positioning and promise
### Lens 3. Moat
### Lens 4. Competitive landscape and white space
(Each lens: In one line; evidence lines (E); inference (I, grade); the output table from `lenses.md`; So what do we do?)

## 4. Layer B: the topic engine
### Lens 5. Topic sources (the pipes)
### Lens 6. Topic pillars and portfolio balance
### Lens 7. Timing: evergreen vs pegged, and peg lag
### Lens 8. Validation: how they know a topic will work
### Lens 9. The angle engine (the flip)
### Lens 10. Series, sequels and format runs
### Summary: how they choose topics and how they know it will work (for the research skill)

## 5. When they post, and why (Lens 25)
### 5.1 Cadence (E)
### 5.2 Slot (E)
### 5.3 Verdict: does timing matter here? (with the noise note)

## 6. Layer C: packaging
### Lens 11. Titles
### Lens 12. The first 30 seconds

## 7. Layer D: script craft
### 7.1 Lens 13. Hook library, ranked by evidence
### 7.2 Lens 14. Beat maps per format (seconds, %, word budgets; measured)
### 7.3 Lens 17. Retention and pacing
### 7.4 Lens 15. Explanation devices and the story bank
### 7.5 Lens 16. Information density
### 7.6 Lens 18. Emotion map
### 7.7 Lens 19. Persuasion levers (and honesty)
### 7.8 Lens 20. Language mix and cultural codes
### 7.9 Lens 21. Persona, voice and signature lines (counts in hits AND misses)
### 7.10 Lens 22. Research method, sources and errors (from the forensics and the verification)

## 8. Layer E: distribution and growth
### Lens 23. Comment, share and save triggers
### Lens 24. Algorithm signals (proxies only)
### Lens 26. Format portfolio and flywheel
### Lens 27. Experiments
### Lens 28. Growth stage and trajectory

## 9. Layer F: money, risk and replication
### Lens 29. Monetisation and sponsor integration
### Lens 30a. Risk register

## 10. What makes a hit vs a miss
### 10.1 Hits vs misses side by side (E)
### 10.2 The pattern table
| Pattern | Hits with it | Misses with it | Median with / without | Group sizes | Above noise? | Holds in one era? | Grade |
|---|---|---|---|---|---|---|---|
### 10.3 Why hits won (I, each tied to E above)
### 10.4 Why misses lost (I, each tied to E above)
### 10.5 Looked at, not proven

## 11. Replicable vs personality-dependent (Lens 30b)
| Tactic | Tag | Why | What we use instead for P |
|---|---|---|---|
Replicability: <n>%.

## 12. Annotated example scripts (not the held-out videos)
### Example 1: "<title>" (<id>): <views>, <length>
| Time | Line (short quote) | Job | Knot state | Connector | Viewer's silent thought |
|---|---|---|---|---|---|

## 13. The 20 most important replicable rules (ranked by evidence strength and effect size)

## 14. Panel review (12 seats, one challenge each, and the answer)
| Seat | Challenge | Answer (fixed where, downgraded, or both sides) |
|---|---|---|

## 15. Scorecard (30 lenses) and Strategy Strength Index
| Lens | Score (0 to 4) | Evidence line | Grade |
|---|---|---|---|
| Layer | Sum / max | Weight | Score |
|---|---|---|---|

## 16. Five-round change log
| Round | Role | What changed |
|---|---|---|
| R1 | Builder | |
| R2 | Skeptic | |
| R3 | Rival strategist | |
| R4 | Replicator | (filled after S10 and S11) |
| R5 | Teacher | (filled at S12) |

## 17. Gaps and the data that would close them
| Gap | Affects | How to close it |
|---|---|---|

## Appendix A. All videos (master table)
## Appendix B. Phrase bank (connector and phrase counts, hits vs misses)
## Appendix C. Method notes (scripts, counting rules, held-out ids)
