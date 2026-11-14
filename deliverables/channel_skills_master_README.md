# Channel skills, master version (5 Nov 2026, with the hard research rules; Kallaway added 10 Nov 2026; NukeIt Topic Finder added 14 Nov 2026)

One download with every skill for **NukeIt**, **Epaphra**, **Think School** and **Kallaway Marketing**, plus the **strategist brain**.

## What is inside

| Folder | What it is |
|---|---|
| `skills/` | The 10 skill folders, ready to copy. |
| `claude_ai_upload/` | The same 10 skills, one zip each, for uploading in the Claude app. |
| `mission_pages/` | The NukeIt, Epaphra and Kallaway mission pages (open in a browser). |
| `sample_outputs/` | 4 research briefs (HTML and PDF) and 8 scripts made with these skills. |
| `NEW_CHANNEL_PIPELINE.md` | The rulebook for adding any new channel, from transcripts to finished skills (in the GitHub repo it runs from one prompt). |

## The 10 skills

| Skill | Use it for |
|---|---|
| `nukeit-research` | NukeIt topics (Topic Finder) and 60 to 120 minute deep research (hard rules). Ends with `brief.html` / `brief.pdf`. Topic picking now lives in `nukeit-topic-finder`; this skill's Topic Finder is the fallback when that skill is not installed. |
| `nukeit-topic-finder` | Finds NukeIt topics on 3 routes (Tamil Nadu, India to Tamil, World to Tamil), ranks every idea in 7 steps, predicts if a trend is still wanted on publish day, and ends with a very short page of GO and MAYBE topics or "No topic for today". Logs every prediction and learns from our YouTube Studio exports. Works in Claude Code (live signals) and Claude chat (web search plus an offline scorer). |
| `nukeit-script` | NukeIt reels and long-form scripts from the brief (Prabha and Swetha). |
| `epaphra-research` | Epaphra-style topics and 60 to 120 minute deep research (hard rules). Ends with the brief. |
| `epaphra-script` | Epaphra-style long scripts (in our own NukeIt identity by default). |
| `thinkschool-research` | Think School-style case-study research, 60 to 120 minutes (hard rules). Ends with the brief. |
| `thinkschool-script` | Think School-style scripts (Codebasics identity by default). |
| `kallaway-research` | Content-science topics in Kallaway Marketing's method (hooks, story, how the feed thinks) and 60 to 120 minute deep research (hard rules). Ends with the brief. |
| `kallaway-script` | Kallaway-style reels and long-form, written in **Tanglish** for our own channel (10 long-form and 8 reel patterns). |
| `channel-strategy-brain` | Decode any new channel and build its mission page and skills. |

Every channel skill also carries the brain inside it (`references/brain/`), worked examples (`references/examples/`) and everything taken from the transcripts. **The transcripts are not needed to use them.**

## Hard research rules (built into the code, 5 Nov 2026)

Use the research skills in **Claude Code**. They follow three hard rules, and the code refuses to go on until all are met:
1. **Time:** Deep Research takes 60 to 120 minutes, set by the type and topic: reel 60 (money, policy, law, health, science, war, history, crime or company filings: 75); long-form up to 8 min 75 (90); 8 to 12 min 90 (105); 12 to 16 min 105 (120); over 16 min 120. It never stops early, and never waits idle: extra time goes into more checking and more stories.
2. **Checks:** every fact is checked 3 to 5 times against different sources (5 for the big numbers in the hook, title and ending, including the original document). If sources disagree, it keeps searching until the original settles it. If a fact is still not clear, or is wrong, it is **eliminated** and never goes into the brief or the script.

3. **Real work, no pretending:** the clock counts only worked minutes. Every check and note is time-stamped, and a gap of more than 6 minutes counts as idle, so waiting or sleeping never passes the clock. If the skill tries to finish early, it is refused and gets a "Do now" list (more checks, original documents, conflicts, stories, the other side), and it must start that work at once.

The brief shows a "Ready" box only when all three rules are met. The NukeIt, Epaphra and Think School sample briefs were made before these rules and are marked "legacy"; the Kallaway sample ("sends vs likes", 10 Nov 2026) was made under them: 60 worked minutes, 32 claims, 24 verified, 8 eliminated.

## Install

**Claude Code (on any computer)**
1. Unzip this file.
2. Copy every folder inside `skills/` into your skills folder:
   - for all projects: `~/.claude/skills/` (Windows: `C:\Users\<you>\.claude\skills\`);
   - or for one project only: `<project folder>/.claude/skills/`.
3. Restart Claude Code. Type `/` and you will see the skill names.

**Claude app (web or desktop)**
1. Open Settings and find the Skills section (under Capabilities; the exact menu name can change).
2. Upload each zip from `claude_ai_upload/`, one at a time. Code execution must be turned on, because the skills run small Python scripts.

**NukeIt Topic Finder: extra notes**
- **Claude Code:** it reads live trends, news, Reddit and Wikipedia, and (with yt-dlp installed) YouTube comments and Tamil YouTube supply. Optional: set `TF_CONTACT` to a team contact so Wikipedia knows who is calling, and `YT_API_KEY` for the free YouTube Data API. Never put a key inside the skill.
- **Claude app:** upload `claude_ai_upload/nukeit-topic-finder.zip` and keep **web search** on. The chat sandbox usually has no outside internet, so it uses web search plus its built-in offline scorer and marks timing and saturation "rough". If your plan lets you allow web domains for code, you can allow `trends.google.com`, `news.google.com`, `wikimedia.org` and `www.reddit.com` (never YouTube).
- **Instagram comments** need Apify, which is paid: the skill states the cost and asks before any run (cap 0.50 USD).
- **Keep both installs on the same version.** Skills do not sync between Claude Code and the Claude app. After a retrain in Claude Code (`model/weights.json` changes), rebuild this zip and upload the new `nukeit-topic-finder.zip` again.

**Needs on the computer:** Python 3. For the PDF of a brief: Playwright (Python or Node); without it, open `brief.html` in a browser and print to PDF. For a script PDF (NukeIt): `pip install reportlab`.

## How to use (3 steps)

1. **Research (in Claude Code):** "Use nukeit-research. Deep research on <topic>." It starts its clock, checks every fact 3 to 5 times and drops what is not clear. You get a folder with `dossier.md`, `claims.jsonl`, `brief.json` and **`brief.html`** (and `brief.pdf` if you ask). The brief has the chosen script pattern, every touch point with a word budget, the stories with notes on how to tell them, the checked numbers with sources, and DO NOT SAY.
2. **Check the brief:** its top box must say "Ready". If it shows a GAP, ask the research skill to fill it.
3. **Script:** "Use nukeit-script with this brief." The skill picks the pattern, writes every beat to its budget, then runs its own checker (`scripts/check_script.py`) for length, timestamps, sources and banned claims before showing you the script.

The same 3 steps work with `epaphra-...`, `thinkschool-...` and `kallaway-...`.

## What changed in this master version (5 rounds)

1. **Patterns:** every video of each channel was labelled with its structure. The script skills now hold every pattern the channel uses (NukeIt 13 reel and 10 long-form, Epaphra 13, Think School 13), each with measured beats and writing instructions.
2. **Storytelling:** each script skill has a story craft file: story types with real examples, recipes and where each story goes.
3. **Research to brief:** research now ends in an HTML or PDF brief that the script skill follows beat by beat.
4. **Tests:** 6 scripts in 2 patterns per channel. Every first draft came out too short, so the skills now have a length and source checker, word budgets and a readiness check on the brief.
5. **Self-sufficient:** examples, snapshots, the brain and the pattern files are inside each skill.

6. **Kallaway Marketing added (10 Nov 2026):** all 103 videos read and decoded; `kallaway-research` and `kallaway-script` (Tanglish). Its end-to-end test also improved the shared tools: the script checker now checks reel beats against the brief's word budget and asks for a comment line in the close; the brief refuses a topic, title or hook that repeats its own DO NOT SAY list; numbers built on the same upstream data count as one source.

Full logs (in the GitHub repo): `docs/skill_build_log/master_v2/` and `docs/skill_build_log/kallaway/test_runs.md`.
