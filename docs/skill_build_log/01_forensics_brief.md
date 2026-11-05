# Layer 1 brief: forensic read of every transcript

You are one of several reader agents. Your job is to read your assigned transcripts **in full, every word**, and reverse engineer two things for each video:
1. **The research:** where every fact came from, what kind of source and website it lives on, what research moves the team made, and where their research is weak or wrong.
2. **The storytelling:** the real incidents, analogies, worked examples, signature phrases, twists and knots that make the script work.

The output feeds the research skill and the script skill for this channel. Read `docs/skill_build_log/00_request_and_plan_2026-11-04.md` first (2 minutes) to understand why this matters.

## What to read

- Your assigned transcripts, in full. Do not skim. If a file is long, read it in parts until the end.
- The earlier notes for the same videos (listed in your prompt), only to avoid repeating what is already known and to check your reading. Your job is the NEW layer: sources, research path, errors, story bank.
- Data files for views, likes, comments and dates (listed in your prompt).

## What to write: one card per video

Use this exact structure. Be concrete. Short points, not paragraphs.

```
### <n>. <title> (<video id>, <date>, <length>, <views> views)

**A. Source ledger** (every fact with a source named or clearly implied)
| at | claim (short) | source as said on air | source type | attribution | real home of this source (site / dataset / document) | tier |
- source type: govt statistic, regulator, central bank, court/judgment, parliament answer, audit (CAG), budget/scheme document, company filing (annual report, DRHP, investor deck, exchange filing), multilateral (IMF, World Bank, UN, WHO, IEA), academic paper, book, think tank, consultancy/broker report, industry body, survey/poll, news outlet, wire, magazine/long-form, documentary, interview/podcast, founder/official statement, social media post, Wikipedia, own calculation, field visit/vox pop, personal experience, none
- attribution: NAMED (exact source said), VAGUE ("reports say", "studies show"), NONE
- real home: where a researcher would actually find it (e.g. "RBI Handbook of Statistics, dbie.rbi.org.in", "NPCI product statistics page, npci.org.in", "company annual report FY25, investor relations page", "PRS India bill summary"). If unsure, write your best lead and mark it (lead).
- tier: 1 (primary: the body that made the number), 2 (reliable secondary: Reuters, Mint, ET, BS, Hindu BusinessLine, broker reports), 3 (weak: blogs, social posts, Wikipedia, unnamed)

**B. Unsourced load-bearing numbers** (numbers spoken with no source; the hook and payoff numbers matter most)

**C. Research moves** (what the team must have done: read a filing, built a timeline from news archives, compared N peers, computed per-day or per-person maths, converted old money, used a map, took a vox pop, read a court order, interviewed an expert, used personal experience). Name the anchor document if there is one.

**D. Research path reconstruction** (the likely 6 to 12 step search path a researcher followed to build this video, in order, with the kind of query and the kind of site at each step)

**E. Suspect claims** (claims that may be wrong, outdated, stretched, mixed definitions, rumour as fact, correlation as cause, cherry-picked comparison, wrong unit, wrong date, misattributed quote). For each: what was said, why it looks suspect, the error type, and the exact check (query + the primary source to check against). Mark the top 3 most load-bearing with (TOP).

**F. Story bank**
- Real incidents and scenes used (who, what, when, where; position in the video as % of runtime; what job it does: hook, proof, emotion, twist, payoff)
- Analogies and metaphors (the analogy -> the concept it explains; is the mapping exact or leaky)
- Worked examples (imagined person or company, the numbers used, what it teaches)
- Twists and knots (each open loop: where it opens, where it closes)
- Emotion and humour beats

**G. Language bank** (signature phrases, connectors, turn words, hedges, CTA lines; under 10 words each, with [m:ss]; for Tanglish channels keep the Tanglish exactly as written)

**H. What a copycat would miss** (one or two lines: the subtle thing that makes this video work)

**I. Loophole and fix** (where the research or the argument is weakest, and the rule our skill should follow to do better)
```

## After all your cards: the batch summary

1. **Source-type table:** count of each source type and attribution level across your batch.
2. **Top named sources:** every source named 2+ times (or very important once), with what it is used for and its real home (site, dataset, document, URL where you know it).
3. **Research-move table:** how often each move appears.
4. **Error-pattern table:** how often each suspect-claim type appears, with the video ids.
5. **Best 10 analogies, best 10 real incidents, best 15 phrases** from the batch.
6. **5 rules for the research skill** and **5 rules for the script skill** that this batch proves (each with the video ids as evidence).

## Rules

- No em dashes or en dashes anywhere in your file. Use commas, colons or hyphens.
- Quotes under 10 words, with [m:ss] (Think School captions have no timestamps: use the approximate position as a % of the transcript, like [~35%]).
- Never quote a line marked `[unclear]`. Numbers marked `[?]` are uncertain: say so.
- Auto-captions mishear numbers and names. If a number looks misheard, say "possible caption error" rather than calling it a channel error.
- Do NOT web search in this layer, unless a claim needs one quick check to be marked correctly. Layer 2 does the verification.
- Write only your one output file. Do not change any other file. No git commands.
- When done, reply with: the output path, the number of videos covered, and your 10 most important findings in short lines.
