# Automations backlog (planned, not built)

**Status: ideas for later. Nothing here runs yet.** Build one only when the user asks (user rule, 11 Nov 2026). When we build one:
1. copy [`_template/`](_template/) to its own folder;
2. follow the rules in [`README.md`](README.md);
3. move it from this list to the index there.

## The free stack (only a Claude plan is paid)

- **Claude plan:** scheduled Claude tasks for the jobs that need reading and judgement.
- **GitHub Actions:** free minutes for the daily "robot" jobs.
- **YouTube Data API:** a free key from Google Cloud. We use the official API because scraping YouTube pages gets blocked: it happened twice in this repo's history (see `docs/PROJECT_HISTORY.md` item 25).
- **Apify:** the free monthly credit, for Instagram only. The `APIFY_TOKEN` repository secret already exists.
- **Looker Studio:** free, with YouTube's own connector, for our own channel's dashboard.
- **Alerts:** a GitHub issue, which makes the GitHub phone app buzz.

## Planned automations

"Full" means the machine does it all. "Half" means the machine collects and drafts, and the strategist decides. Duty numbers are from Employment Agreement Clause 4 (see [`../Operations/general/2026-11-11_strategist-role-time-split/`](../Operations/general/2026-11-11_strategist-role-time-split/)).

| # | Automation | Duty | Level | How it will work (simple) | Cost |
|---|---|---|---|---|---|
| 1 | Performance dashboard | 17 | Full | Looker Studio with YouTube's own connector. Sign in once with the channel's Google account; the charts refresh every day by themselves. | Free |
| 2 | Competitor outlier alerts | 5 | Full | A GitHub robot wakes up every morning and asks the YouTube API for every competitor's new videos. It compares each video with that channel's normal views. At 3x or more, it opens a GitHub issue and your phone buzzes. Competitor list: [`../Strategy/nukeit/2026-11-11_growth-strategy/`](../Strategy/nukeit/2026-11-11_growth-strategy/). | Free |
| 3 | Instagram competitor check | 5 | Full | The same robot, once a week, through Apify. | Free within Apify's monthly credit |
| 4 | Posting checks | 15 | Full | The morning robot checks every new upload: language set to Tamil, chapters, a link to the previous episode, sources in the description. If anything is missing, your phone buzzes. | Free |
| 5 | Weekly slot check | 24 | Full | The robot checks whether the week's long video went live by the fixed slot (proposed: Friday 6 PM IST). If not, an alert goes out. | Free |
| 6 | File organiser | 23 | Full | Claude Code in this repo: say "save this", and CLAUDE.md's folder rules decide where it goes, update the index and push. Already works today; nothing to build. | Free |
| 7 | **Trend scan, pillar-only** | 4 | Half | A scheduled Claude task every morning. Strict rules below. Engine: the `nukeit-topic-finder` skill (built 14 Nov 2026, `.claude/skills/nukeit-topic-finder/`); the scheduled task itself is still not built. | Free with the Claude plan |
| 8 | Platform changes note | 6 | Half | A Claude task once a month reads YouTube's official blog and Help pages and writes "what changed, what we should do". | Free with the Claude plan |
| 9 | Monthly results note | 18 | Half | Once a month, Claude reads the robot's data files and writes "what worked, what didn't, 3 suggestions". The strategist decides. | Free with the Claude plan |
| 10 | Calendar helper | 2 | Half | Claude turns approved topics into the content calendar and reminds people of deadlines. Topics are approved by the strategist. | Free with the Claude plan |
| 11 | Brand voice check | 19 to 22 | Half | Before posting, Claude checks every script and title against the brand rules. It flags problems; a person fixes them. | Free with the Claude plan |
| 12 | Team briefs | 12 to 14 | Half | Claude turns the final script into an editor brief and a thumbnail brief. Sending and follow-up stay human. | Free with the Claude plan |

**Not automatable** (needs the strategist): duties 1, 3, 7, 8, 9, 10, 11 and 16 (strategy, campaigns, ideas, hooks, formats, scripts, management talks).

## Rules for #7, the trend scan (user rule, 11 Nov 2026)

1. **Look:** every morning, scan Google Trends (India, Tamil Nadu), YouTube trending in India, and Tamil and business news.
2. **Keep only topics that fit one of our 4 pillars** (from the [growth strategy](../Strategy/nukeit/2026-11-11_growth-strategy/)):
   - Business stories and models: hidden owners, system maps of mass Tamil worlds, the decline or paradox of brands Tamils use, Tamil Nadu company stories.
   - Marketing and consumer psychology: "why brands do this to you".
   - Industry deep dives: money systems (banks, cards, UPI, IRCTC), "where your ₹100 goes", inside Tamil Nadu businesses.
   - Trending: only when it hits the viewer's wallet or a mass Tamil passion (gold price, IPL, Budget, festival sales).
3. **Each kept topic must also pass the topic filter** (all 5 yes, from the growth plan):
   - Is it something Tamils buy, use, love or fear losing?
   - Is there a hidden "who profits" system with 3 or more players?
   - Is there a rupee or data shock for the first 10 seconds?
   - Can we prove it with sources, bills or access?
   - Is it a new angle, not the crowded list (Tata Nano, Dabbawala, Maruti)?
4. **Auto-reject:** policy debates, politics, forecasts, foreign or unknown subjects, pure tech.
5. **Output:** up to 10 topics. For each: the pillar, the money angle, why now (with a date), and source links.
6. **If nothing fits: write exactly "No topic for today"**, plus one line on why. Never pad the list to reach 10.
7. It only suggests. The strategist picks.
8. Where the daily note is saved is decided when we build it (rule 6 in [`README.md`](README.md)).
