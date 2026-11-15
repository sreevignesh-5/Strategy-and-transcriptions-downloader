export const meta = {
  name: 'nukeit-topic-finder-listening-retry',
  description: 'Rerun of agent 4 only (Tamil audience listening) after a network cut stopped it',
  phases: [
    { title: 'Listening', detail: 'Tamil viewer comments, Reddit, Tamil news, Instagram (rerun)' },
  ],
}

const A = args
const CONTEXT = `
You are one member of a sequential research team. The goal: build the best possible "topic finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel. The skill must find topics that will get views from Tamil viewers, predict whether a topic will still work when the video is published, and explain why in very simple words.

TODAY: ${A.date}. Lead time from picking a topic to publishing is 1 to 2 weeks (research, script, shoot, edit). A trending topic must still be wanted 1 to 2 weeks later; a timeless topic must give viewers a reason to watch.

THE CHANNEL (from our strategy of 11 to 14 Nov 2026):
- NukeIt (@NukeIt_Official): 89.5K subscribers. Long-form median about 15K views; last 4 long videos about 43K. Hits: IPL as a 50,000 crore business 324K; one family controls Pepsi/KFC 198K; who really runs India 107K; GTA 6 strategy 59K; How credit cards really work 56K; IRCTC who profits 30K. Misses: NEET protest 6K, RTE rich and poor kids 4K, Jana Nayagan box office forecast 9K. Shorts: historic median about 54K, newest 13 about 11K; standalone "Why..." Shorts about 81K typical; ad breakdowns used to get very high views.
- Niche: Business and Marketing Explained Through Storytelling, for ordinary Tamil viewers. Promise: we show Tamil people who really profits from the things they buy, use and love, and how brands play with their minds.
- 4 pillars: business stories and models 35%; marketing and consumer psychology 25%; industry deep dives 25% (money systems like banks, cards, UPI, IRCTC; "where your 100 rupees goes"; inside Tamil Nadu businesses); trending 15% (only when it hits the wallet or a mass Tamil passion like gold, IPL, Budget, festival sales).
- Topic filter: yes only if it is something Tamils buy, use, love or fear losing, with a "who profits" story inside. No policy debates, no politics, no forecasts, no foreign or unknown subjects, no pure tech, no stock tips.
- Three topic routes all work: (1) directly Tamil Nadu; (2) India story with a Tamil angle; (3) world story brought to Tamil viewers (directly or via India).
- 5 to 6 long videos a month (10 to 15 minutes) plus 4 standalone Shorts a week.
- Competitor facts: faceless AI channels (Biznez Stories, Paisa Stories, Mr.Tamilan) get big raw views with very low like rates; topic veins in Tamil case-study channels: FMCG/food/retail 1.91x channel median, rise and fall 1.52x, autos 1.39x, local business earnings 1.24x, tech/startups 0.66x, "X vs Y" 0.65x. Nobody in Tamil owns marketing and consumer psychology.

KEY FILES (read-only; never run git commands that change anything):
- Repo clone: ${A.repo}
- Strategy pages and research: ${A.repo}/Strategy/nukeit/2026-11-11_growth-strategy/ (NukeIt_6_Month_Strategy.html, NukeIt_Growth_Action_Plan.html, NukeIt_Competitor_Analysis.html, research/00_synthesis_notes.md to 05_market.md, data/)
- NukeIt transcripts: ${A.repo}/channels/nukeit/transcripts/ (longform_tanglish/ including the subfolder "Nuke by me transcripts", reels_68_tanglish.txt); decodes: ${A.repo}/channels/nukeit/research/strategy_decode/MASTER_DECODE.md; topic method: ${A.repo}/channels/nukeit/playbook/topic_selection_method.md; backlog: ${A.repo}/channels/nukeit/research/longform_topic_backlog.md; data: ${A.repo}/channels/nukeit/data/
- Existing (older, 5 Nov) research skill with a basic Topic Finder mode: ${A.repo}/.claude/skills/nukeit-research/ (SKILL.md, references/topic_engine.md, topic_method_and_platform.md, source_atlas.md)
- Work folder for this project: ${A.work} (inputs/ holds raw competitor video lists: tamil_raw_channels/*.json with 8,775 Tamil long videos, english_raw_tabs/, NukeIt exact CSVs, and the original ChatGPT strategy chat).

WORKING RULES:
- Mark every point EVIDENCE (with the number and source URL or file) or INFERENCE. Cite web sources with URL and date. Prefer primary sources (papers, official docs, the original data).
- Environment: Windows, Git Bash. Use python (3.14; numpy, pandas, scikit-learn, scipy, feedparser, requests installed; yt-dlp as python -m yt_dlp). Run python with -X utf8 when printing Tamil. Heredocs can mangle backslashes, so write scripts to files with the Write tool, then run them.
- Be gentle with websites: pause between requests; on HTTP 429 or a bot check, wait and slow down, never loop fast.
- You may save code and data files (py, csv, tsv, json) under ${A.work}. A guard may block you from writing markdown report files: do not try to work around it. Your FINAL MESSAGE is the deliverable: put your complete findings there, in markdown.
- House style for your text: plain simple English, no em dashes or en dashes.
`

phase('Listening')
const r4 = await agent(CONTEXT + `
NOTE: this is a rerun. The first attempt at this task stopped after a few minutes because the internet connection dropped (API error ENOTFOUND); it saved nothing, so start fresh. Save raw data to files as you go (one file per video or feed) so work is not lost if the connection drops again. If a request fails with a network error, wait 30 to 60 seconds and retry a few times before moving on.\nYOUR TASK (agent 4 of 5): listen to real Tamil viewers. What do they ask for, complain about, share, and want explained? This tells the skill what our audience is willing to spend time on.
Sources (free first):
1. YouTube comments with yt-dlp (works from this machine): python -m yt_dlp --skip-download --write-comments --write-info-json --extractor-args "youtube:max_comments=150,all,0,0;comment_sort=top" -o "<folder>/%(id)s" <video URL>. Take about 30 to 40 videos: NukeIt's 8 biggest long videos and 6 biggest Shorts, plus top recent videos from Epaphra, Money Pechu, Madan Gowri (business or money ones), A2D, Boss Wallah Tamil, Biznez Stories, Paisa Stories and Mr.Tamilan Case Study (find video IDs from ${A.work}/inputs/tamil_raw_channels/*.json, which lists titles and views). Pause about 4 to 6 seconds between videos and stop if YouTube blocks you. Save raw comments under ${A.work}/research/listening/.
2. Reddit through RSS (JSON is blocked): top posts of the past month and year from r/Chennai, r/TamilNadu, r/india (keep Tamil Nadu and money or business ones), r/IndiaInvestments or r/personalfinanceindia (money worries), e.g. https://www.reddit.com/r/Chennai/top/.rss?t=month. Use the post titles and summaries.
3. Google News RSS in Tamil (https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta) and English Tamil Nadu business search, to see what the Tamil news agenda is right now.
4. Instagram comments: OPTIONAL. Only if it is cheap and easy, use the Apify MCP tools (load with ToolSearch, names start with mcp__Apify__) with a hard total cap of 0.50 US dollars for this whole task, for comments on a handful of top recent posts from Tamil business or money creators. If the cost is unclear, skip it and say so.
Analyse (read the comments yourself; code can help count):
- Comment intents: questions ("why...", "how...", "explain..."), requests for a next video, disagreements, personal stories, money worries, praise for a specific part, complaints (too long, too slow, clickbait, wrong facts).
- The top 25 things Tamil viewers want explained, ranked by how often and how strongly they appear, each mapped to our 4 pillars and to a topic route.
- What they reward (likes on comments that praise a specific kind of reveal or value) and what they punish.
- Language signals (Tamil script, Tanglish, English) and what that suggests.
- Anything that says NukeIt's audience is different from competitors' audiences.
Deliver the findings with counts and example comments (short quotes, translated to English, no names), plus a repeatable listening method the skill can run each time (exact commands and what to count).`, { label: 'Tamil audience listening', phase: 'Listening' })

const t = typeof r4 === 'string' ? r4 : JSON.stringify(r4 || '')
return { r4: { chars: t.length, head: t.slice(0, 600) } }
