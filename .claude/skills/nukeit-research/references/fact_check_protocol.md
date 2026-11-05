# Fact-check protocol (L5)

## Hard rules (user rule, 5 Nov 2026; enforced by `scripts/research_guard.py`, `make_brief.py` and the script checker)
- **Two statuses reach the brief:** VERIFIED (at least 3 independent agreeing checks; 5 for load-bearing numbers, including the opened original; every disagreeing check resolved by the original document) and ELIMINATED (wrong, or still not clear after searching further; never used). The words below (PARTLY, UNVERIFIED, FAILED and the extra labels) are working notes while checking; none of them may reach the brief or the script.
- **Statements and estimates** are verified as what they are: "X said ..." or "the report estimates ..." needs 3 checks that X or the report really said it, with the date.
- **Each check is logged** in the claim's `checks` list with `research_guard.py check` (origin, url, tier, value found, agrees yes or no, opened yes or no, time). Syndicated copies count once, under their origin.
- **Conflict:** search more sources; the original decides (`research_guard.py resolve`). Not clear by the end of the clock, or wrong: `research_guard.py eliminate`.

## Working status words while checking (from our Oct 2026 fact-checks; under the hard rules only VERIFIED reaches the brief)
| Word | Meaning | Can it go on air? |
|---|---|---|
| VERIFIED | a Tier 1 source, or two independent solid sources agree | yes |
| PARTLY | only trade or secondary reports, or sources disagree | only with a label: "reported", "tracker estimate", "according to PTI" |
| UNVERIFIED | no confirmation found | no |
| FAILED | checked and wrong | no; goes to DO NOT SAY |
Extra labels: ESTIMATE, SINGLE SOURCE, PROPOSAL ONLY, OUTDATED, MISATTRIBUTED, RUMOUR, OUR CALC, COMPANY SAYS, TRACKER.

## The evidence bar
1. Every hook, title and payoff number: Tier 1 plus a second independent source, both dated.
2. Every other on-air number: Tier 1, or Tier 2 with the Tier 1 found and named.
3. Open the page and read the number in context. A search snippet is never a source.
4. Check the number on the video's planned posting date, not just "it was true once". Search "latest <series>" once per series.
5. Recompute every derived number (per day, per person, X times, shares). Write inputs, operation, result.
6. Company claims stay "company says". Trackers stay "tracker estimate". Founder statements are a source for what the founder said, not for the fact.
7. **When pages cannot be opened** (a blocked network, a paywall, a dead link): a number read only through a search page is SINGLE SOURCE (PARTLY) unless two independent outlets agree, or it reproduces from a Tier 1 table or a real bill or filing. Count only documents actually opened toward the Tier 1 gate, and list in the dossier's Gaps every Tier 1 document to open before recording (test runs, 5 Nov 2026: direct page opens were blocked in the cloud session).
8. **Two money figures compared:** same period (pro-rate a part-year figure before comparing it with a full-year one), same table (regulator's rate vs what people pay after a subsidy), same accounts (standalone vs consolidated).

## Rumours and allegations
- A rumour is said only as a rumour, with who spread it and the official denial if any (the June 2025 "₹3,000 UPI" rumour was denied by the government; it is a different story from the Sep 2026 MDR FAQ).
- An allegation needs the institution that made it (court, regulator, auditor, police), its date, and the other side's reply. Never a motive.
- A policy change needs the regulator's dated notice, and its start date. Proposals stay "proposed".

## Money, health and safety
- No buy or sell calls. Add "not investment advice" wherever money choices are discussed (SEBI's 29 Jan 2025 circular on unregistered finfluencers).
- Add the protective fact when the topic could scare: DICGC ₹5 lakh cover, legal limits, how to complain.
- Health: say what the study measured, on whom, and when; no cure claims.

## Tamil Nadu and politics
- Name parties and leaders only with dated official facts; never take a side.
- State vs central: check which government runs the scheme and who pays.

## The claim log
Every claim goes into `claims.jsonl` (format in `dossier_template.md`). The script skill may use only claims with status VERIFIED under the hard rules above (a legacy brief made before 5 Nov 2026 allowed PARTLY with a label).

## When you cannot verify
Say so in the Gaps section. Never fill a gap with a guess. A strong line without a source is rewritten around what is known ("exact number public-aa illa, aana ...").
