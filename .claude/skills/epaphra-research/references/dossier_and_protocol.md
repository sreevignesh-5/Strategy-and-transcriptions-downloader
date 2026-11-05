# Dossier template and fact-check protocol

## 1. Where to save
`channels/epaphraa/research/dossiers/<YYYY-MM-DD>_<topic-slug>/dossier.md` and `claims.jsonl` beside it. If the work is for another channel in this repo, save under that channel's folder.

## 2. dossier.md
```
# Dossier: <topic> (target <8 to 10 | 15 to 20> min, checked on <date>)

## 1. Snapshot
- Pillar | angle type | story frame (from epaphra-script)
- The household sentence or scene:
- The flip: Most think <X>. Actually <Y>. It matters to you because <Z>.
- The viewer decision it answers:
- Peg and decision window (or evergreen):
- Title draft (under 40 characters) and the claim it rests on (claim id)

## 2. Hook material
- Cold-open scene (real, or a composite clearly labelled as one)
- The "aanaa" contradiction + one shock number in a local unit (claim id)
- Field proof teaser (planned call, visit, test)
- 3 to 5 viewer questions
- The long loop to hold until about 85 to 90% (and how it pays off)

## 3. Chapter material (5 to 9 numbered steps that climb)
| # | Step (culprit, layer, stage or fix) | Question it answers | Example | Real numbers (claim ids) | The "aanaa" turn | Close line |

## 4. The household model
Every step with real rates, recomputed, reconciled with the national number. Labelled "example" where the numbers are illustrative.

## 5. The reversal (55 to 70% in)
"I thought X, then I found Y": the evidence for each side (claim ids).

## 6. The verdict and the tool
The core answer; a usable tool (rating table, rules, checklist) built only from verified claims.

## 7. Story bank (real, dated)
| Incident | Who, what, when, where | Source | Job (hook, proof, emotion, twist, payoff) |
Aim for 4 to 6 in a 15 to 20 minute video.

## 8. Analogy kit
3 to 5 household analogies (theatre seat, toll road vs street, five-leg chair, tea shop), each with the concept it maps and where it leaks.

## 9. Field requests
Calls (who, what to ask), visits, a small experiment, an expert (name, role, the 3 questions). Mark each "planned".

## 10. The other side
Strongest counter-case; for allegations, the institution, date and the accused's reply.

## 11. Numbers (checked)
| id | number | definition (what, whom, period, unit, body) | source URL | date | status |

## 12. DO NOT SAY (failed claims and why)
## 13. Sponsor and partner notes (and what they may NOT be used to prove)
## 14. Re-check before recording (fast-moving facts with dates)
## 15. Gaps
## 16. Sources
## 17. Hand-off: "Ready for epaphra-script: frame <F>, length <L>, flip <...>, <N> verified numbers, <N> stories, loop <...>."
```

## 3. claims.jsonl
One JSON object per line: `id, claim, number, entity, metric, unit, period, base, source, url, published, checked, tier, type (quoted | computed), calc (for computed), status, evidence_class (fact | estimate | allegation | company says | sponsor says | rumour | survey), second_source, used_in, note`.

## 4. Status words and the evidence bar
**Hard rules (user rule, 5 Nov 2026; enforced by `scripts/research_guard.py`, `make_brief.py` and the script checker).**
- **Two statuses reach the brief:** VERIFIED (at least 3 independent agreeing checks; 5 for load-bearing numbers, including the opened original; every disagreeing check resolved by the original document) and ELIMINATED (wrong, or still not clear after searching further; never used). The words below (PARTLY, UNVERIFIED, FAILED and the extra labels) are working notes while checking; none of them may reach the brief or the script.
- **Statements and estimates** are verified as what they are: "X said ..." or "the report estimates ..." needs 3 checks that X or the report really said it, with the date.
- **Each check is logged** in the claim's `checks` list with `research_guard.py check` (origin, url, tier, value found, agrees yes or no, opened yes or no, time). Syndicated copies count once, under their origin.
- **Conflict:** search more sources; the original decides (`research_guard.py resolve`). Not clear by the end of the clock, or wrong: `research_guard.py eliminate`.

- Under the hard rules only VERIFIED (3 to 5 independent agreeing checks) goes on air; PARTLY, UNVERIFIED and FAILED are working notes that end as VERIFIED or ELIMINATED. (Legacy briefs before 5 Nov 2026 allowed PARTLY with a spoken label.)
- Hook, title, verdict and payoff numbers: 5 independent checks, including the opened Tier 1 original.
- Open the page and read the number in context; never a search snippet.
- Check the number on the planned publish date; search "latest" once per series.
- Recompute every derived number; write the calculation.
- **When pages cannot be opened** (a blocked network, a paywall, a dead link): a number read only through a search page is PARTLY unless two independent outlets agree, or it reproduces from a Tier 1 table or a real bill. Count only documents actually opened toward the Tier 1 gate, and list in Gaps every Tier 1 document to open before recording (test runs 1 and 2, 5 Nov 2026: direct page opens were blocked in the cloud session).

## 5. Special cases
- **Allegations:** institution, date, the accused's reply; never a motive. Epaphra's Gadkari segment is the model (facts on one side, allegations on the other).
- **Rumours:** only as a rumour, with the official denial.
- **Science and health:** name the study and its limits; no cure claims; a care line for suicide, rape or death topics, with a helpline where fitting.
- **Money:** "not investment advice"; risk said with return; no product pushes.
- **Politics:** dated official facts for every party; never take a side; end on the viewer's verdict question.
- **Sponsors:** disclose; sponsor numbers are "company says" and never the proof.
