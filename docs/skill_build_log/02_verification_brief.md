# Layer 2 brief: web verification, error catalogue and source atlas

Layer 1 readers wrote forensics files for every transcript (`channels/<ch>/research/skill_decode/forensics_*.md`). Each card has a source ledger, a research path, suspect claims (top 3 marked TOP) and a loophole. Your job is to turn that into two things the research skill will rely on:

1. **The error catalogue:** what this channel actually gets wrong, proven against original sources, and the guardrail that stops our skill from repeating it.
2. **The source atlas:** where this channel's facts really come from, organised so a researcher can go straight to the right website, dataset or document for any topic type.

Read `docs/skill_build_log/00_request_and_plan_2026-11-04.md` first.

## Part 1: verify claims (the error catalogue)

1. Read every forensics file assigned to you in full. Collect all suspect claims marked (TOP), plus any other claim that is a hook number, a payoff number or a sweeping causal claim.
2. Pick the claims to check: the number in your prompt, spread across topic types and years, most load-bearing first. Skip claims that are pure caption errors (misheard numbers), but count them.
3. For each claim, check it **live on the web against the original source** (the body that made the number: regulator, ministry, filing, court, multilateral, original paper). Open the page; never rely on a search snippet. Check what was true **on the video's date** and what is true **now**.
4. Verdict, one of:
   - **CORRECT** (matches the original source for that date)
   - **OUTDATED** (was true once, stale on the video's date or now)
   - **WRONG** (the original source says something else)
   - **STRETCHED** (a real number used to claim more than it proves: correlation as cause, one study as consensus, a projection as fact, a cherry-picked year)
   - **MIXED DEFINITIONS** (two numbers with different definitions compared as if the same)
   - **UNSOURCEABLE** (no original source found after an honest search; may be invented or folklore)
   - **CAPTION ERROR** (the channel was probably right; the transcript misheard)
5. For each: what was said (short), the truth with the source URL and its date, the error type, how much it matters (does it change the video's argument? yes/no), and the **guardrail**: the one rule that would have caught it.

## Part 2: the source atlas

1. From the source ledgers in your forensics files, list every source family the channel relies on, grouped by topic type (for example: Indian macro and money; banking and payments; companies and markets; government budgets and schemes; courts and law; Tamil Nadu state data; health and science; geopolitics and energy; tech and AI; history; culture and society; consumer prices and brands).
2. For each source: what it is, what kind of claim it is good for, its tier (1 primary, 2 reliable secondary, 3 weak), and **its real home**: the exact website, section or dataset where a researcher finds it (for example "RBI DBIE, dbie.rbi.org.in, Handbook of Statistics on Indian Economy"; "NPCI UPI product statistics, npci.org.in/what-we-do/upi/product-statistics"). **Open each main URL to confirm it exists and holds that data.** Mark any you could not open.
3. Add the stronger primary source where the channel used a weak one (for example, the channel cited a news article; the atlas names the ministry dataset the article came from).
4. Add a short **"research path by topic type"**: for each topic type, the order in which a top researcher should hit sources (peg news, then the official document, then data, then filings, then history and scenes, then the other side).

## Output

One file, path in your prompt, with these sections:
1. Summary (10 lines): the channel's research strengths and its 5 most common failure patterns, with counts.
2. Claim checks (table): id, video, claim, verdict, truth + source URL + date, error type, matters?, guardrail.
3. Error pattern catalogue: each pattern, how often, example ids, the guardrail, and how the research skill should test for it.
4. Source atlas by topic type (with confirmed URLs).
5. Research path by topic type.
6. Gaps: what you could not check and why.

## Rules

- Use web search and open the pages. Never write a number from memory. Date every source.
- No em dashes or en dashes in your file. Short, plain English.
- Quotes from transcripts under 10 words.
- Be fair: a simplification for a general audience is not an error unless it changes the meaning. Say when the channel was right.
- Write only your output file. No git commands.
- Reply at the end with: the output path, how many claims you checked, the verdict counts, and the 8 most important guardrails.
