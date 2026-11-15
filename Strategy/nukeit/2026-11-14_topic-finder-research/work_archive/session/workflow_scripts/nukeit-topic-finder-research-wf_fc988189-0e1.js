export const meta = {
  name: 'nukeit-topic-finder-research',
  description: 'Sequential research for the NukeIt topic-finder skill: our videos, audience psychology, trend timing, Tamil audience listening, dual-mode skill packaging',
  phases: [
    { title: 'Our videos', detail: 'decode NukeIt transcripts and data for topic selection' },
    { title: 'Psychology', detail: 'audience psychology, YouTube algorithm, topic selection science' },
    { title: 'Trend timing', detail: 'attention decay literature plus an empirical Wikipedia study for India' },
    { title: 'Listening', detail: 'Tamil viewer comments, Reddit, Tamil news, Instagram' },
    { title: 'Packaging', detail: 'how one skill works in Claude Code and Claude Chat' },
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

phase('Our videos')
const r1 = await agent(CONTEXT + `
YOUR TASK (agent 1 of 5): decode NukeIt's own videos for TOPIC SELECTION.
Read in full: every long-form transcript (both folders), all 68 reel transcripts, MASTER_DECODE.md, topic_selection_method.md, longform_topic_backlog.md, the strategy research report 01_nukeit_diagnosis.md, and the exact data (${A.work}/inputs/longform_exact_2026-11-11.csv and shorts_timeline_2026-11-11.csv; ${A.repo}/channels/nukeit/data/reel_labels.tsv).
Deliver:
1. For every long-form video: topic, route (Tamil Nadu direct / India with Tamil angle / world to Tamil), pillar, the "what is in it for me" moment (what the viewer gets), the curiosity engine (the question that keeps people watching), views and how it did against the median, and in one line why it hit or missed and what was missing.
2. Topic-level patterns that predict views on this channel, with the numbers (long-form, Shorts and reels separately). Separate what is solid from what rests on 1 or 2 videos.
3. What makes a topic big enough for a 10 to 15 minute story: from the hits, count how many players in the money system, how many numbers, how many turns or reveals; give a practical "scope test" a topic finder can apply BEFORE research.
4. The complete list of topics NukeIt already made (long-form titles, Shorts titles from the CSV, reel labels) grouped by theme, so the skill can avoid repeats; mark which are worth a sequel.
5. A DO NOT PITCH list (from the backlog and the decode) with reasons.
6. Gaps: under the new 4 pillars, which kinds of topics NukeIt has never tried but its own data says should work. Be specific.
7. The viewer value types you see in the hits (saving money, protecting yourself, social currency, pride, pure curiosity, etc.), with examples.`, { label: 'decode our videos', phase: 'Our videos' })

phase('Psychology')
const r2 = await agent(CONTEXT + `
YOUR TASK (agent 2 of 5): the science of why people click, watch and share, and how top strategists pick topics. This becomes the skill's scoring brain.
First read: ${A.repo}/Strategy/nukeit/2026-11-11_growth-strategy/research/04_strategists.md (what Paddy Galloway, YouTube's own team and others say) and 05_market.md (Tamil market facts). Do not redo that work; build on it.
Then research primary sources on the web (papers, books' original authors, official YouTube sources): curiosity and the information gap (Loewenstein 1994 and later work); emotion and sharing (Berger and Milkman 2012, high arousal); Berger's STEPPS (Contagious); news values (Galtung and Ruge 1965; Harcup and O'Neill 2017); self-relevance and "what is in it for me" (self-reference effect, personal relevance in attention); loss aversion and money fear (Kahneman and Tversky); social comparison and identity, in-group and regional pride; uses and gratifications theory; what YouTube says about satisfaction and viewer value (Creator Insider, Todd Beaupre, Rene Ritchie). Also look for any research or reliable reporting on Indian and Tamil audiences' content preferences.
Deliver:
1. A "why people watch" model: 8 to 12 drivers. For each: a one-line plain definition, the evidence (source, year, finding), HOW TO DETECT it in a topic idea before making the video, a 0 to 3 scoring scale with examples, and a NukeIt or Tamil example.
2. A "value for viewer" taxonomy (what the viewer gets: save money, avoid a loss, look smart to friends, feel proud, understand something they always wondered, be entertained by a story...), with how to test a topic for each.
3. Saturation: how to judge if a topic is already overdone (and when a crowded topic still works with a new angle), with a practical check the skill can run on YouTube search results.
4. What makes a topic make viewers SIT for 10 to 15 minutes (topic-level, not scripting): open questions, stakes, a system to reveal, a twist available, a personal payoff.
5. Indian and Tamil specifics that change the weights.
6. A ranked list of the 10 strongest, evidence-backed rules for picking a topic, each with its source.`, { label: 'psychology and algorithm', phase: 'Psychology' })

phase('Trend timing')
const r3 = await agent(CONTEXT + `
YOUR TASK (agent 3 of 5): can we predict whether a trending topic will still be wanted 1 to 2 weeks later, when our video comes out? Build evidence from the literature AND from real data.
A. Literature (primary sources): Crane and Sornette 2008 (PNAS, YouTube view dynamics, endogenous vs exogenous bursts); Lorenz-Spreen et al. 2019 (Nature Communications, accelerating dynamics of collective attention); Szabo and Huberman 2010 (predicting popularity from early views); Leskovec, Backstrom and Kleinberg 2009 (news cycle); anything solid on Google Trends or search interest after news peaks (the "explainer window": people search for explanations after a news spike). Summarise what each means for a 1 to 2 week lead time.
B. Empirical study with free data (Wikimedia pageviews REST API, no key needed; send a descriptive User-Agent like "NukeIt-topic-research/1.0 (research script)"):
   - Pull the daily "top-per-country" list for India (https://wikimedia.org/api/rest_v1/metrics/pageviews/top-per-country/IN/all-access/YYYY/MM/DD) for every day from 2026-04-01 to 2026-10-31 (pause about 0.3 s between calls).
   - Find articles that spiked (entered the list). Take a sample of at least 150 distinct spike events (dedupe by article; skip Main Page, Special pages, and always-on articles like Google or XXX).
   - For each, fetch its daily pageviews (per-article API, its project) from 30 days before to 30 days after the peak. Compute: days of rise before the peak, ratio at peak+7, peak+14, peak+21 versus the peak, half-life, and whether interest stays above 2x its pre-spike baseline at +14.
   - Classify each event by type (scheduled event like a sports final, festival, budget or product launch; sudden news like a death, disaster, crime or scandal; film or entertainment release; business or economy news; policy or government announcement; person suddenly in the news; recurring yearly topic). Use the article title and a quick look at the dates; label carefully.
   - Report the persistence by type: median and spread of the +7 and +14 ratios, and the share of events still above 2x baseline at +14. Also check whether Tamil Wikipedia (ta) articles behave differently, using a smaller sample if needed.
   Save code and data under ${A.work}/research/trend_study/ (py and csv files).
C. From A and B, write a simple, testable rule set the skill can use: given a trend today (with its type, its age in days, and its last 7 days of interest), estimate the chance it is still worth a video at +7 and +14 days. Also list the signals the skill can fetch for free to judge a trend: Google Trends daily RSS for India (https://trends.google.com/trending/rss?geo=IN works), Google News RSS in Tamil and English, Wikipedia pageviews, YouTube search results, and Reddit RSS (https://www.reddit.com/r/Chennai/top/.rss?t=week works; the JSON API is blocked). GDELT returned HTTP 429 from this machine.
D. A short section on scheduled future pegs for Tamil viewers in the next 3 months from ${A.date} (festivals, IPL auction, budget, school and exam calendar, sales, cinema releases, monsoon): give the dates you can verify with sources, marked verified or estimated.`, { label: 'trend timing study', phase: 'Trend timing' })

phase('Listening')
const r4 = await agent(CONTEXT + `
NOTE: this is a rerun. The first attempt stopped because the internet connection dropped (API error ENOTFOUND) and it saved nothing, so start fresh. Save raw data to files as you go (one file per video or feed) so work is not lost if the connection drops again. If a request fails with a network error, wait 30 to 60 seconds and retry a few times before moving on.
YOUR TASK (agent 4 of 5): listen to real Tamil viewers. What do they ask for, complain about, share, and want explained? This tells the skill what our audience is willing to spend time on.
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

phase('Packaging')
const r5 = await agent(CONTEXT + `
NOTE: this is a rerun. The first attempt stopped because the internet connection dropped (API error ENOTFOUND), so start fresh. Keep short notes of what you have read in a file under ${A.work}/research/packaging_notes.json as you go, so work is not lost if the connection drops again. If a fetch fails with a network error, wait 30 to 60 seconds and retry a few times before moving on.
YOUR TASK (agent 5 of 5): design how ONE skill works well in both Claude Code and Claude Chat (claude.ai), and fits this repo's skill system.
1. Read official docs (docs.claude.com / support.claude.com / anthropic.com): Agent Skills format (SKILL.md frontmatter fields and limits for name and description, folder layout, references and scripts, progressive loading), using skills in Claude Code, uploading custom skills to claude.ai (zip format, where to upload, plan requirements), code execution in claude.ai (what Python packages exist, whether the sandbox has internet access, file outputs such as HTML or PDF), and web search availability in claude.ai. Cite URLs.
2. Read this repo's skill conventions: ${A.repo}/.claude/skills/nukeit-research/ (structure, SKILL.md style, scripts), ${A.repo}/tools/skill_kit/, ${A.repo}/channels/skills_registry.json, ${A.repo}/docs/NEW_CHANNEL_PIPELINE.md, ${A.repo}/docs/skill_build_log/master_v2/build_zip.py and build_snapshots.py (how skills are zipped and made to work without the repo).
3. YouTube Studio exports: what columns a creator can export (Analytics advanced mode: views, impressions, impressions CTR, average view duration, average percentage viewed, subscribers gained, traffic sources), so the skill can later learn from the channel's own audience data. Cite YouTube Help.
Deliver a concrete build spec:
- Folder layout for a new skill "nukeit-topic-finder" (names of SKILL.md sections, reference files, scripts).
- Code mode vs Chat mode: what each does (live data collectors in Code; web search plus an offline scorer in Chat), and how the SKILL.md tells Claude which mode it is in and what to do if code execution or network is missing.
- How the prediction model ships so it runs offline (pure Python, no third-party packages), and how a later "retrain with my audience data" step works.
- How the final output is produced in both modes (a very short HTML page; PDF optional), and the style rules.
- How it registers in this repo (registry, zip, the older nukeit-research Topic Finder mode pointing to it) without breaking existing build tools; list exact changes.
- Limits and risks (token use, rate limits, YouTube blocking, frontmatter length).`, { label: 'Code and Chat packaging', phase: 'Packaging' })

const out = { r1, r2, r3, r4, r5 }
const summary = {}
for (const k of Object.keys(out)) {
  const t = typeof out[k] === 'string' ? out[k] : JSON.stringify(out[k] || '')
  summary[k] = { chars: t.length, head: t.slice(0, 600) }
}
return summary