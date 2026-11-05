# Channel skills build: the request and the plan (4 Nov 2026)

## 1. The user's request (4 Nov 2026, spoken, lightly cleaned)

> Go through the script, go through this GitHub repo fully. I just want to create skill files for channels: Think School, NukeIt and Epaphra. For Think School I already made two skills: a research one and a script writer one. The research skill must understand the transcripts we have for that channel, reverse engineer them, and research like the same channel. If the channel's researcher is not there, the research should go on with even better accuracy using the skill. For the script: the same kind of words, analogies and stories, like a master scriptwriter. Basically a master scriptwriter and a master researcher, built by reverse engineering the whole transcription without leaving any single word.
>
> For Think School: if anything is missing, add it and upload to GitHub. Do the same process for NukeIt and Epaphra. Everything must be in GitHub. If you can recollect the skill-creation work I did earlier for Epaphra (it was lost when the account changed), use that data.
>
> Take a long time (even 5 hours is fine). Run it many times (4 to 5 or more). Analyse the transcripts and take the minute details. When you read a script you should know where the data came from: locate the website and the kind of websites, what type of sources and what type of research they do.
>
> When I give a topic to the research skill, it must complete the research in 60 to 120 minutes, with proper multi-layer checks, in original sources only. It is highly informative content, so no fake information. The script skill must then write the script in about 30 minutes, always using the multi-checked research, with the channel's storytelling, analogies and scripting method, and real incidents and stories here and there so people are not bored.
>
> Results must be exactly like how these channels do it: story, analysis, depth, storytelling structure and facts retained; words can be replaced to some extent. The research skill must decode their pattern and the sources they use, and if they make mistakes, fix them, so our skill is more powerful than their research. Top researching and top scripting skills compared with theirs. If there is a loophole, fix it.

## 2. The user's answers to the 3 questions (4 Nov 2026)

1. **Scope:** build all of it: the 6 channel skills (research + script for Think School, NukeIt, Epaphra) **plus** the 2 mission HTML pages (NukeIt, Epaphra) **plus** the universal strategist brain skill from the 24 Oct request.
2. **NukeIt formats:** both long-form and reels, in one research skill and one script skill, each with a long-form mode and a reel mode.
3. **Saving:** push to the session branch `claude/modest-cerf-9xijm4` and to `main`.

## 3. What already exists (inputs)

- Think School account skills (v2, not in the repo until now): `case-study-research-engine`, `case-study-script-writer`. Copies saved in `docs/skill_build_log/thinkschool_account_skills_v2/` as the baseline.
- Think School: 199 transcripts, `ThinkSchool_Analysis_and_Findings.md`, `findings.md`, 10 batch notes, `research_engine/Case_Study_Machine.html`.
- 24 Oct stage 1 (lost account, saved in GitHub): per-video cards and MASTER_DECODE for NukeIt and Epaphra (`channels/<ch>/research/strategy_decode/`), `channels/nukeit/research/strategy_decode/research_method.md`, `docs/strategy_brain_framework.md`, `docs/strategy_skill_requirements_from_user.md` (every user rule, with evidence).
- NukeIt: scripting playbook, topic method, fact logs with DO NOT SAY list, briefs, Reel 1 (approved) and review notes.

## 4. Deliverables and where they go

| # | Deliverable | Path |
|---|---|---|
| 1 | Think School research skill (v3) | `.claude/skills/thinkschool-research/` |
| 2 | Think School script skill (v3) | `.claude/skills/thinkschool-script/` |
| 3 | NukeIt research skill (long-form + reels) | `.claude/skills/nukeit-research/` |
| 4 | NukeIt script skill (long-form + reels) | `.claude/skills/nukeit-script/` |
| 5 | Epaphra research skill | `.claude/skills/epaphra-research/` |
| 6 | Epaphra script skill | `.claude/skills/epaphra-script/` |
| 7 | Strategist brain skill (any channel) | `.claude/skills/channel-strategy-brain/` |
| 8 | NukeIt mission page | `channels/nukeit/playbook/nukeit_mission_page.html` |
| 9 | Epaphra mission page | `channels/epaphraa/playbook/epaphra_mission_page.html` |

Each skill is a folder: `SKILL.md` (the run book) plus `references/` (source atlas, error catalogue, phrase bank, story and analogy bank, worked examples, templates). Claude Code loads `.claude/skills/` automatically when the repo folder is opened.

## 5. The build plan (multi-layer, 5 passes)

1. **Layer 1, forensic read (every word):** reader agents read every transcript in full and write forensics files per batch: source ledger, research moves, research-path reconstruction, suspect claims, story/analogy/phrase bank, loopholes. Output: `channels/<ch>/research/skill_decode/`.
2. **Layer 2, web verification:** checker agents verify the most load-bearing suspect claims against original sources, build each channel's error catalogue (what they got wrong and the guardrail that prevents it) and a source atlas with real URLs.
3. **Layer 3, draft:** one builder per channel writes the research + script skill pair; one builder writes the strategist brain; page builders write the mission pages.
4. **Layer 4, critique and test (twice):** fresh critics review each skill against the user's requirements, run a replication test (a held-out real video: does the skill reproduce its research and structure?) and a dry run on a new topic. Builders revise after each critique. Logs: `docs/skill_build_log/`.
5. **Layer 5, final polish:** rule sweep (no em or en dashes, no emojis in layouts, short quotes only, every rule tagged evidence vs judgment), render pages at desktop and phone width, save history, push.

## 6. House rules every agent follows

- No em dashes or en dashes anywhere. Use commas, colons or hyphens.
- Short, point-wise, plain English a 10-year-old can follow.
- Quotes from transcripts: under 15 words, with [m:ss]. Never quote `[unclear]` lines. Treat `[?]` numbers as uncertain.
- Tag findings: **E** evidence (a count, a line, a data-file number), **I** inference (our reading), **X** external fact (from the web, with URL and date).
- Never copy whole lines or scripts from a channel. Copy structure, craft, rhythm and short connector phrases only.
- Never write a number from memory. Never present rumours as facts.
- Analysis only: do not change files other than your own output file. No git commands.
