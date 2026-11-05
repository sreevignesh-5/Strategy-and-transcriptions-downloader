# NukeIt research dossier template

Save as `channels/nukeit/research/dossiers/<YYYY-MM-DD>_<topic-slug>/dossier.md`, with the claim log beside it as `claims.jsonl`. Short points and tables. No em or en dashes.

## dossier.md

```
# Dossier: <topic> (<long-form | reel>, checked on <date>)

## 1. Snapshot
- Format: long-form (5 to 7 min, about 152 words a minute: 760 to 1,060 words, median 949) | reel (45 s, 100 to 130 words, median 107)
- Pillar: P1 to P7 | Label: NOW (window: <dates>) or TIMELESS
- Strategy: the NukeIt hit this copies (<title>, <views>)
- The flip: "<X> is not <Y>, it's <Z>"
- The silent question for line 1: <the private task the viewer does in their head>
- Thesis in one line:

## 2. Why now and why Tamil people will click
- Peg: <dated event> (<URL>, <date>) or "timeless"
- Tamil stake: <data, not guesses: a TN number, a Tamil brand, a star, a city price>

## 3. The system map (who pays whom)
| Player | Role | Money in | Money out | Number + claim id |
Every arrow has a number from the claim log.

## 4. Hook material
- The guess ladder: obvious guess 1, guess 2, the real (taboo or absurd) answer
- The contrast pair (two numbers that should not both be true)
- The snap line (one number that makes the viewer react)
- Held-back identity (long-form): what to withhold until 60 to 80% in

## 5. Knots (the questions the video opens and closes)
| Knot | Opens at | Closes with (fact + claim id) |

## 6. Mechanism and the one-rupee walk
- The mechanism in 3 plain lines
- Follow one ₹100 / one ticket / one seat through the system, every step with a claim id and every rule included (or "simplified" said)

## 7. Story bank (real, dated)
| Incident | Who, what, when, where | Source | Where it fits (hook, proof, twist, payoff) |
Long-form: 3 or 4. Reel: 1 or 2.

## 8. Analogy and cast kit
- 2 or 3 analogies from Tamil daily life or cinema, each with the concept it maps and where it leaks
- A cast idea (film family, umpire, employer, exam topper) for long-form

## 9. Numbers (checked)
| id | Number | Plain meaning | Source (URL) | Date | Status (VERIFIED / PARTLY / tracker / estimate / single source / our calc) |
Reel: 3 or 4 on air. Long-form: as many as the spine needs, each with a comparison.

## 10. The other side and the careful line
- Strongest counter-case:
- Safety fact (DICGC, legal limit, "not investment advice"):
- Careful: "we should ..."

## 11. Field requests (ground truth)
- Price check / vox pop question / prop test / expert to ask

## 12. DO NOT SAY (claims that failed, with why)

## 13. Re-check before recording
Fast-moving items with the date to re-check (box office, fee start dates, prices, auction dates).

## 14. Gaps (what could not be verified)

## 15. Sources (full list with links and dates)

## 16. Hand-off
"Ready for nukeit-script: format <F>, pillar <P>, flip <...>, silent question <...>, <N> verified numbers, <N> stories."
```

## claims.jsonl (one JSON object per line)

```
{"id": "C01", "claim": "McDonald's had 45,356 restaurants at end 2025, about 95% franchised",
 "number": "45,356; 95%", "entity": "McDonald's Corp", "metric": "restaurants; share franchised",
 "unit": "count; %", "period": "31 Dec 2025", "base": "systemwide restaurants",
 "source": "McDonald's Form 10-K FY2025", "url": "https://www.sec.gov/...", "published": "2026-02",
 "checked": "2026-11-05", "tier": 1, "type": "quoted", "status": "VERIFIED",
 "second_source": "...", "used_in": "Layer 2", "note": ""}
```
`type` is "quoted" or "computed" (computed rows add `"calc": "inputs, operation, result"`). `status` uses the words in `fact_check_protocol.md`.
