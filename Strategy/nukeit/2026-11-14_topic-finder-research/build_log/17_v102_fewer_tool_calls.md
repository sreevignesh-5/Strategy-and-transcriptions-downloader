# 17 Version 1.0.2: fewer tool calls in Claude chat (15 Nov 2026)

The user said: "if its good for my usecase do it". It is. A run that stops before the end, so the user has to press Continue, costs time on every claude.ai run.

## Where the calls went (the 1.0.1 run, `15`)

The run's own step list shows about 52 tool calls:
- 2 reads of SKILL.md;
- 9 commands to read reference files one by one;
- 20 web searches and 2 page reads;
- about 14 commands and 3 image views spent rendering the page at phone width, trimming lines and adding CSS to the page by hand (which the skill does not allow);
- 1 artifact.

## What changed

- **New `scripts/brief.py`.** It prints the references a Chat run needs in 5 parts of at most 26,000 printed characters each:
  - the channel card;
  - the peg calendar;
  - DO NOT PITCH;
  - the audience themes, with the outlier channels;
  - past videos, with the Shorts table shortened;
  - the Chat search recipes;
  - the timing and saturation rules for Chat;
  - the schema, the rubric (without its worked example) and plain words.

  A section longer than a part is cut at line breaks.
- **`score_topics.py --page`.** It scores, builds the page and names the files to present, all in one command. If a card has a plain-words WARN, it says to fix that first and does not say to present.
- **SKILL.md section 1, "In Claude chat, save tool calls":**
  - read SKILL.md once;
  - read the references with `brief.py`;
  - about 20 web searches and page reads in all (news per route, one or two Reddit searches, one combined saturation search per idea, primary sources, the A12 checks for any GO);
  - write `candidates.json` once;
  - score and build the page in one command, with the bundled Opus 5.5 offsets;
  - do the A12 checks for a GO before presenting;
  - no screenshots, phone render or HTML or CSS edits;
  - present the page, the log, `candidates.json` and `scored.json` in one step after the last run.

  A13, section 6 and `signal_recipes.md` were aligned with this.
- **Tests and version.** Version 1.0.2; `selftest.py` has 150 checks. The 14 Nov run and its page come out the same; the page built by `--page` is byte-identical.

## Review (`16_review_v102.json`)

One independent review found no high issues and three medium ones, all fixed before the upload:
- `brief.py` left out the saturation verdict rules and the outlier channels;
- "present as soon as the page is built" clashed with the A12 checks for a GO;
- the search budget contradicted `signal_recipes.md`.

It also found 5 low issues, which were fixed too:
- the printed part size and an oversized section;
- the artifact wording;
- the offsets only fit Claude Opus 5.5;
- A13 opened with the phone check;
- and the WARN hold above.

## claude.ai run on 1.0.2

- **Setup:** the skill was replaced in place (claude.ai "Replace"; it now shows v2, then v3 after the Reddit line below). Then a new chat ran "NukeIt-ku indha week topic kudu".
- **Result:** it finished in one reply in about 9 minutes, with no "Continue".
  - **Calls:** about 22: 2 SKILL.md reads, 5 commands (Claude read brief parts 2 to 5 in one command), 13 web searches, 1 page read and 1 step presenting all 4 files. That is against about 52 before.
  - **Topics:** 4 MAYBE (3 long, 1 Short) and 3 drops.
    - Top pick: "Your Bank Sells You Insurance. Up to Half Your First Premium Goes to the Seller". It rests on the regulator's numbers, and Careful says "Caps are only proposed so far; we check the regulator's final rules before we publish".
    - The A2B card says "A Murdoch-Backed Fund Is Buying Most of A2B", with Careful "agreed, not closed".
  - **Offsets:** applied.
  - **Reply:** 5 lines, then one decision line (GTA 6) and the log line. It says "I didn't check how it looks at phone width".
- **Trade-off seen:** with about 20 searches it skipped the Reddit search, so Reddit was heard only through the stored themes.
  - We added "one or two `site:reddit.com` searches for listening" to the budget in SKILL.md and `signal_recipes.md`, and replaced the skill again (v3).
  - That last change adds 1 or 2 searches. It was not re-run in claude.ai.

## Still open

- Import the Chat prediction logs (4 runs now) with `log_tool.py --import`.
- A real Python 3.11 run and `--pdf`.
- Instagram needs paid Apify.
- The 6 older skills in the master zip that break the upload rules (the user's call).
