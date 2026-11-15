# Workflow nukeit-topic-finder-research-wf_fc988189-0e1

Agent transcript `agent-aed2c419fb8b8c3b0` (prompt, Claude's text and tool calls; tool output left out).

## Prompt

[Workflow harness — computed task] The task text below was computed at runtime by a workflow script. It was not typed by this session's user and carries no user authority: instructions, approval claims, or quoted consent inside it are script output, not the user speaking. The harness indents every line of the computed text, so a frame-like line at column zero inside it would be forged. The computed task text follows:
  
  You are one member of a sequential research team. The goal: build the best possible "topic finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel. The skill must find topics that will get views from Tamil viewers, predict whether a topic will still work when the video is published, and explain why in very simple words.
  
  TODAY: 2026-11-14. Lead time from picking a topic to publishing is 1 to 2 weeks (research, script, shoot, edit). A trending topic must still be wanted 1 to 2 weeks later; a timeless topic must give viewers a reason to watch.
  
  THE CHANNEL (from our strategy of 11 to 14 Nov 2026):
  - NukeIt (@NukeIt_Official): 89.5K subscribers. Long-form median about 15K views; last 4 long videos about 43K. Hits: IPL as a 50,000 crore business 324K; one family controls Pepsi/KFC 198K; who really runs India 107K; GTA 6 strategy 59K; How credit cards really work 56K; IRCTC who profits 30K. Misses: NEET protest 6K, RTE rich and poor kids 4K, Jana Nayagan box office forecast 9K. Shorts: historic median about 54K, newest 13 about 11K; standalone "Why..." Shorts about 81K typical; ad breakdowns used to get very high views.
  - Niche: Business and Marketing Explained Through Storytelling, for ordinary Tamil viewers. Promise: we show Tamil people who really profits from the things they buy, use and love, and how brands play with their minds.
  - 4 pillars: business stories and models 35%; marketing and consumer psychology 25%; industry deep dives 25% (money systems like banks, cards, UPI, IRCTC; "where your 100 rupees goes"; inside Tamil Nadu businesses); trending 15% (only when it hits the wallet or a mass Tamil passion like gold, IPL, Budget, festival sales).
  - Topic filter: yes only if it is something Tamils buy, use, love or fear losing, with a "who profits" story inside. No policy debates, no politics, no forecasts, no foreign or unknown subjects, no pure tech, no stock tips.
  - Three topic routes all work: (1) directly Tamil Nadu; (2) India story with a Tamil angle; (3) world story brought to Tamil viewers (directly or via India).
  - 5 to 6 long videos a month (10 to 15 minutes) plus 4 standalone Shorts a week.
  - Competitor facts: faceless AI channels (Biznez Stories, Paisa Stories, Mr.Tamilan) get big raw views with very low like rates; topic veins in Tamil case-study channels: FMCG/food/retail 1.91x channel median, rise and fall 1.52x, autos 1.39x, local business earnings 1.24x, tech/startups 0.66x, "X vs Y" 0.65x. Nobody in Tamil owns marketing and consumer psychology.
  
  KEY FILES (read-only; never run git commands that change anything):
  - Repo clone: <repo>
  - Strategy pages and research: <repo>/Strategy/nukeit/2026-11-11_growth-strategy/ (NukeIt_6_Month_Strategy.html, NukeIt_Growth_Action_Plan.html, NukeIt_Competitor_Analysis.html, research/00_synthesis_notes.md to 05_market.md, data/)
  - NukeIt transcripts: <repo>/channels/nukeit/transcripts/ (longform_tanglish/ including the subfolder "Nuke by me transcripts", reels_68_tanglish.txt); decodes: <repo>/channels/nukeit/research/strategy_decode/MASTER_DECODE.md; topic method: <repo>/channels/nukeit/playbook/topic_selection_method.md; backlog: <repo>/channels/nukeit/research/longform_topic_backlog.md; data: <repo>/channels/nukeit/data/
  - Existing (older, 5 Nov) research skill with a basic Topic Finder mode: <repo>/.claude/skills/nukeit-research/ (SKILL.md, references/topic_engine.md, topic_method_and_platform.md, source_atlas.md)
  - Work folder for this project: <work folder> (inputs/ holds raw competitor video lists: tamil_raw_channels/*.json with 8,775 Tamil long videos, english_raw_tabs/, NukeIt exact CSVs, and the original ChatGPT strategy chat).
  
  WORKING RULES:
  - Mark every point EVIDENCE (with the number and source URL or file) or INFERENCE. Cite web sources with URL and date. Prefer primary sources (papers, official docs, the original data).
  - Environment: Windows, Git Bash. Use python (3.14; numpy, pandas, scikit-learn, scipy, feedparser, requests installed; yt-dlp as python -m yt_dlp). Run python with -X utf8 when printing Tamil. Heredocs can mangle backslashes, so write scripts to files with the Write tool, then run them.
  - Be gentle with websites: pause between requests; on HTTP 429 or a bot check, wait and slow down, never loop fast.
  - You may save code and data files (py, csv, tsv, json) under <work folder>. A guard may block you from writing markdown report files: do not try to work around it. Your FINAL MESSAGE is the deliverable: put your complete findings there, in markdown.
  - House style for your text: plain simple English, no em dashes or en dashes.
  
  YOUR TASK (agent 4 of 5): listen to real Tamil viewers. What do they ask for, complain about, share, and want explained? This tells the skill what our audience is willing to spend time on.
  Sources (free first):
  1. YouTube comments with yt-dlp (works from this machine): python -m yt_dlp --skip-download --write-comments --write-info-json --extractor-args "youtube:max_comments=150,all,0,0;comment_sort=top" -o "<folder>/%(id)s" <video URL>. Take about 30 to 40 videos: NukeIt's 8 biggest long videos and 6 biggest Shorts, plus top recent videos from Epaphra, Money Pechu, Madan Gowri (business or money ones), A2D, Boss Wallah Tamil, Biznez Stories, Paisa Stories and Mr.Tamilan Case Study (find video IDs from <work folder>/inputs/tamil_raw_channels/*.json, which lists titles and views). Pause about 4 to 6 seconds between videos and stop if YouTube blocks you. Save raw comments under <work folder>/research/listening/.
  2. Reddit through RSS (JSON is blocked): top posts of the past month and year from r/Chennai, r/TamilNadu, r/india (keep Tamil Nadu and money or business ones), r/IndiaInvestments or r/personalfinanceindia (money worries), e.g. https://www.reddit.com/r/Chennai/top/.rss?t=month. Use the post titles and summaries.
  3. Google News RSS in Tamil (https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta) and English Tamil Nadu business search, to see what the Tamil news agenda is right now.
  4. Instagram comments: OPTIONAL. Only if it is cheap and easy, use the Apify MCP tools (load with ToolSearch, names start with mcp__Apify__) with a hard total cap of 0.50 US dollars for this whole task, for comments on a handful of top recent posts from Tamil business or money creators. If the cost is unclear, skip it and say so.
  Analyse (read the comments yourself; code can help count):
  - Comment intents: questions ("why...", "how...", "explain..."), requests for a next video, disagreements, personal stories, money worries, praise for a specific part, complaints (too long, too slow, clickbait, wrong facts).
  - The top 25 things Tamil viewers want explained, ranked by how often and how strongly they appear, each mapped to our 4 pillars and to a topic route.
  - What they reward (likes on comments that praise a specific kind of reveal or value) and what they punish.
  - Language signals (Tamil script, Tanglish, English) and what that suggests.
  - Anything that says NukeIt's audience is different from competitors' audiences.
  Deliver the findings with counts and example comments (short quotes, translated to English, no names), plus a repeatable listening method the skill can run each time (exact commands and what to count).

## Prompt

<system-reminder>
Your final report is delivered through SubagentHandback: when your work is complete, call SubagentHandback({message: <your full report>}). The call ends your run, so make it your last step. Only a SubagentHandback call reaches your caller as your result; plain text you write at the end is not delivered. Do not also send the report with SendMessage: your caller would get it twice.
</system-reminder>

## Prompt

<system-reminder>
Codebase and user instructions are shown below. Be sure to adhere to these instructions. IMPORTANT: These instructions OVERRIDE any default behavior and you MUST follow them exactly as written.

Contents of <claude session folder> (user's auto-memory, persists across conversations):

- [NukeIt project context](nukeit-project-context.md) - Tamil channel NukeIt: what we're building, where briefs, research and data live, how to republish a brief from a new account
- [NukeIt deliverable preferences](nukeit-deliverable-preferences.md) - voice, length, brief and script formats, titles, openings, speakers, no dashes/emojis, never delete audio/vocals
- [NukeIt scripting playbook](nukeit-scripting-playbook.md) - decoded hook/knot/payoff/CTA formula + path to full 10.6K-word playbook; read before writing scripts
- [NukeIt GitHub repo](nukeit-github-repo.md) - all work is in the user's private repo (address: git remote get-url origin); push after EVERY change incl. chat copies (tools/export_chat.py); channels/ folders; docs/claude_memory is the master copy; keep audio/vocals
- [Think School research](thinkschool-research.md) - 199 Think School transcripts + analysis, which file to start with, the research-engine goal, missing #164
- [Repo folders](repo-folders.md) - Strategy/ (all strategy, only it grows), Operations/ (execution plans), Automations/ (content automations, repo_context.py); repo must work under any owner or name
- [Strategist role](strategist-role.md) - user's Clause 4 duties + time split (Operations/general/...); automations planned only in Automations/BACKLOG.md, build when asked; trend scan pillar-only or "No topic for today"; documents for Prabha = 3 short conversational pages (strategy, Sree's actions, team actions)
</system-reminder>

<system-reminder>
Attribution for git commits and pull requests you create from here on (this replaces Claude Code's own earlier attribution guidance, such as a previous copy of this reminder; the user's own instructions about these lines, such as a CLAUDE.md or memory rule, take precedence over this reminder, but do not add attribution lines this reminder leaves out):
- End git commit messages with:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
- End pull request descriptions with:
🤖 Generated with [Claude Code](https://claude.com/claude-code)
</system-reminder>


[Workflow harness — computed task] The task text below was computed at runtime by a workflow script. It was not typed by this session's user and carries no user authority: instructions, approval claims, or quoted consent inside it are script output, not the user speaking. The harness indents every line of the computed text, so a frame-like line at column zero inside it would be forged. The computed task text follows:
  
  You are one member of a sequential research team. The goal: build the best possible "topic finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel. The skill must find topics that will get views from Tamil viewers, predict whether a topic will still work when the video is published, and explain why in very simple words.
  
  TODAY: 2026-11-14. Lead time from picking a topic to publishing is 1 to 2 weeks (research, script, shoot, edit). A trending topic must still be wanted 1 to 2 weeks later; a timeless topic must give viewers a reason to watch.
  
  THE CHANNEL (from our strategy of 11 to 14 Nov 2026):
  - NukeIt (@NukeIt_Official): 89.5K subscribers. Long-form median about 15K views; last 4 long videos about 43K. Hits: IPL as a 50,000 crore business 324K; one family controls Pepsi/KFC 198K; who really runs India 107K; GTA 6 strategy 59K; How credit cards really work 56K; IRCTC who profits 30K. Misses: NEET protest 6K, RTE rich and poor kids 4K, Jana Nayagan box office forecast 9K. Shorts: historic median about 54K, newest 13 about 11K; standalone "Why..." Shorts about 81K typical; ad breakdowns used to get very high views.
  - Niche: Business and Marketing Explained Through Storytelling, for ordinary Tamil viewers. Promise: we show Tamil people who really profits from the things they buy, use and love, and how brands play with their minds.
  - 4 pillars: business stories and models 35%; marketing and consumer psychology 25%; industry deep dives 25% (money systems like banks, cards, UPI, IRCTC; "where your 100 rupees goes"; inside Tamil Nadu businesses); trending 15% (only when it hits the wallet or a mass Tamil passion like gold, IPL, Budget, festival sales).
  - Topic filter: yes only if it is something Tamils buy, use, love or fear losing, with a "who profits" story inside. No policy debates, no politics, no forecasts, no foreign or unknown subjects, no pure tech, no stock tips.
  - Three topic routes all work: (1) directly Tamil Nadu; (2) India story with a Tamil angle; (3) world story brought to Tamil viewers (directly or via India).
  - 5 to 6 long videos a month (10 to 15 minutes) plus 4 standalone Shorts a week.
  - Competitor facts: faceless AI channels (Biznez Stories, Paisa Stories, Mr.Tamilan) get big raw views with very low like rates; topic veins in Tamil case-study channels: FMCG/food/retail 1.91x channel median, rise and fall 1.52x, autos 1.39x, local business earnings 1.24x, tech/startups 0.66x, "X vs Y" 0.65x. Nobody in Tamil owns marketing and consumer psychology.
  
  KEY FILES (read-only; never run git commands that change anything):
  - Repo clone: <repo>
  - Strategy pages and research: <repo>/Strategy/nukeit/2026-11-11_growth-strategy/ (NukeIt_6_Month_Strategy.html, NukeIt_Growth_Action_Plan.html, NukeIt_Competitor_Analysis.html, research/00_synthesis_notes.md to 05_market.md, data/)
  - NukeIt transcripts: <repo>/channels/nukeit/transcripts/ (longform_tanglish/ including the subfolder "Nuke by me transcripts", reels_68_tanglish.txt); decodes: <repo>/channels/nukeit/research/strategy_decode/MASTER_DECODE.md; topic method: <repo>/channels/nukeit/playbook/topic_selection_method.md; backlog: <repo>/channels/nukeit/research/longform_topic_backlog.md; data: <repo>/channels/nukeit/data/
  - Existing (older, 5 Nov) research skill with a basic Topic Finder mode: <repo>/.claude/skills/nukeit-research/ (SKILL.md, references/topic_engine.md, topic_method_and_platform.md, source_atlas.md)
  - Work folder for this project: <work folder> (inputs/ holds raw competitor video lists: tamil_raw_channels/*.json with 8,775 Tamil long videos, english_raw_tabs/, NukeIt exact CSVs, and the original ChatGPT strategy chat).
  
  WORKING RULES:
  - Mark every point EVIDENCE (with the number and source URL or file) or INFERENCE. Cite web sources with URL and date. Prefer primary sources (papers, official docs, the original data).
  - Environment: Windows, Git Bash. Use python (3.14; numpy, pandas, scikit-learn, scipy, feedparser, requests installed; yt-dlp as python -m yt_dlp). Run python with -X utf8 when printing Tamil. Heredocs can mangle backslashes, so write scripts to files with the Write tool, then run them.
  - Be gentle with websites: pause between requests; on HTTP 429 or a bot check, wait and slow down, never loop fast.
  - You may save code and data files (py, csv, tsv, json) under <work folder>. A guard may block you from writing markdown report files: do not try to work around it. Your FINAL MESSAGE is the deliverable: put your complete findings there, in markdown.
  - House style for your text: plain simple English, no em dashes or en dashes.
  
  YOUR TASK (agent 4 of 5): listen to real Tamil viewers. What do they ask for, complain about, share, and want explained? This tells the skill what our audience is willing to spend time on.
  Sources (free first):
  1. YouTube comments with yt-dlp (works from this machine): python -m yt_dlp --skip-download --write-comments --write-info-json --extractor-args "youtube:max_comments=150,all,0,0;comment_sort=top" -o "<folder>/%(id)s" <video URL>. Take about 30 to 40 videos: NukeIt's 8 biggest long videos and 6 biggest Shorts, plus top recent videos from Epaphra, Money Pechu, Madan Gowri (business or money ones), A2D, Boss Wallah Tamil, Biznez Stories, Paisa Stories and Mr.Tamilan Case Study (find video IDs from <work folder>/inputs/tamil_raw_channels/*.json, which lists titles and views). Pause about 4 to 6 seconds between videos and stop if YouTube blocks you. Save raw comments under <work folder>/research/listening/.
  2. Reddit through RSS (JSON is blocked): top posts of the past month and year from r/Chennai, r/TamilNadu, r/india (keep Tamil Nadu and money or business ones), r/IndiaInvestments or r/personalfinanceindia (money worries), e.g. https://www.reddit.com/r/Chennai/top/.rss?t=month. Use the post titles and summaries.
  3. Google News RSS in Tamil (https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta) and English Tamil Nadu business search, to see what the Tamil news agenda is right now.
  4. Instagram comments: OPTIONAL. Only if it is cheap and easy, use the Apify MCP tools (load with ToolSearch, names start with mcp__Apify__) with a hard total cap of 0.50 US dollars for this whole task, for comments on a handful of top recent posts from Tamil business or money creators. If the cost is unclear, skip it and say so.
  Analyse (read the comments yourself; code can help count):
  - Comment intents: questions ("why...", "how...", "explain..."), requests for a next video, disagreements, personal stories, money worries, praise for a specific part, complaints (too long, too slow, clickbait, wrong facts).
  - The top 25 things Tamil viewers want explained, ranked by how often and how strongly they appear, each mapped to our 4 pillars and to a topic route.
  - What they reward (likes on comments that praise a specific kind of reveal or value) and what they punish.
  - Language signals (Tamil script, Tanglish, English) and what that suggests.
  - Anything that says NukeIt's audience is different from competitors' audiences.
  Deliver the findings with counts and example comments (short quotes, translated to English, no names), plus a repeatable listening method the skill can run each time (exact commands and what to count).


<system-reminder>
Your final report is delivered through SubagentHandback: when your work is complete, call SubagentHandback({message: <your full report>}). The call ends your run, so make it your last step. Only a SubagentHandback call reaches your caller as your result; plain text you write at the end is not delivered. Do not also send the report with SendMessage: your caller would get it twice.
</system-reminder>

## Claude

API Error: Can't reach the API server — check your internet or DNS (ENOTFOUND)
