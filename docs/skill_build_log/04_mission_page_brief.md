# Mission page brief (NukeIt and Epaphra)

One HTML page per channel that shows, top to bottom, **how the channel works**: what it picks, when it posts, how it knows a topic will work, the angle, how it researches, how it scripts and tells stories, what makes a hit and what flops, and how we replicate it. The user reads it to understand the channel and explain it to others. "From top to bottom, from in and out, whatever I missed also you analyse."

## Read first
1. `docs/skill_build_log/00_request_and_plan_2026-11-04.md`.
2. `docs/strategy_skill_requirements_from_user.md` Part E (the Case Study Machine page: what to match, E2, and where to beat it, E3, plus the suggested sections, E4) and Part B1 (format rules for pages).
3. The model page: `channels/thinkschool/research_engine/Case_Study_Machine.html` (open it and read the HTML).
4. Your channel's decodes (listed in your prompt): stage 1 MASTER_DECODE and channel data and timing, Layer 1 forensics, Layer 2 verification and atlas, and the channel's research and script skills in `.claude/skills/` if they exist yet.

## Sections (adapt, keep the order)
1. Hero: channel, evidence base (how many videos read, data date), the strategy in one line.
2. Big picture: a "Say it in one line" box, then 6 stat cards (big number, label, one-line meaning).
3. The scoreboard: what hit and what flopped (views, likes, comments, dates), with the outlier idea explained simply.
4. Part 1, Topics and timing: pillars, how topics are chosen, how they know it will work, NOW vs TIMELESS, posting days and times, peg lag, what they avoid.
5. Part 2, Research: the kinds of sources they use (from the source atlas), the research path, where their research is strong, where it slips (from the error catalogue), and how our research skill does better.
6. Part 3, Script and storytelling: the video map with time ticks, hook types with short real lines, how knots open and close, the explanation tricks, story injection, the words they use, endings and CTAs, what makes a hit vs a miss.
7. One worked example: one real video decoded from topic choice to script lines (short quotes only).
8. Cheat sheet: one table.
9. How we replicate it: what we copy, what we improve, and which skill to use (`/<channel>-research`, `/<channel>-script`).
10. Footer: how we found this, evidence vs judgment, data caveats, date.

## Design rules (hard)
- No icons, no emojis, no images of logos. Use numbers, colour and type.
- No em dashes or en dashes anywhere, including number ranges ("60 to 120").
- Short points, easy English a 10-year-old can follow. No paragraphs longer than 3 lines.
- Show evidence next to every pattern (views, ids, dates) and mark judgment visibly (a small "our reading" label) so evidence and inference never mix.
- Two colour worlds like the model page: one for research, one for script.
- Pictures that explain a mechanism (a video timeline with ticks, a tension curve, a source pyramid, hit vs flop bars) drawn with HTML and CSS or inline SVG. No external chart libraries needed.
- Self-contained: one HTML file. Google Fonts are allowed, but it must read well with system fonts if they fail. No other external files.
- Colours as CSS variables on `:root`, with a dark theme under `@media (prefers-color-scheme: dark)`. Body has an explicit background.
- Max content width about 1040 px. At phone width (390 px) everything stacks, nothing scrolls sideways, with a 16 px side gutter.
- Tanglish quotes in Roman script, under 15 words, with [m:ss] and the video id.
- Voice: NukeIt page in "we / our" (we work with NukeIt). Epaphra page describes Epaphra in third person ("Epaphra does X"), and the "how we replicate" parts in "we".

## Check before you finish
Render the page with Playwright (Chromium is pre-installed; `require('playwright')` works; `chromium.launch()` needs no options) at 1280 px and 390 px width, full page, and look at the screenshots yourself (Read the PNG files). Fix overlap, overflow, tiny text, broken tables. Then run: `grep -nP '\x{2013}|\x{2014}' <file>` must return nothing.

Write only your page file and screenshots in the scratchpad. No git commands. Reply with the path, the section list, and anything a critic should check.
