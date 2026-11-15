# Agent 5 report: one "nukeit-topic-finder" skill that works in Claude Code and in Claude chat

Labels: **[E]** = EVIDENCE (number plus a source URL or file, read 14 Nov 2026). **[I]** = INFERENCE (my design judgment). House style: no em or en dashes, plain English.

## 0. Bottom line

1. **[E]** A single skill folder can run on both surfaces if its frontmatter uses only the 6 spec keys. claude.ai uploads accept only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Any other key (for example `when_to_use` or `argument-hint`) is a hard upload error. Sources: https://code.claude.com/docs/en/skills ("Using skill frontmatter outside Claude Code") and anthropics/skills `quick_validate.py`.
2. **[E]** The claude.ai chat sandbox has no outside internet by default. The default egress setting is "package managers only" (https://support.claude.com/en/articles/12111783). So in Chat the skill must use Claude's **web search tool** for signals and a **pure Python offline scorer**. In Code, Python scripts collect live signals.
3. **[E]** Write every script for **Python 3.11, standard library only**. The API code container runs Python 3.11, and its package list has no requests, feedparser or yt-dlp (https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool). I tested this: urllib plus xml.etree read Google Trends RSS (IN-TN), Wikimedia pageviews and Google News RSS (Tamil) with HTTP 200 (`research/stdlib_probe.py`).
4. **[E]** Watch out for one 3.11 trap. `ast.parse(..., feature_version=(3, 11))` does **not** catch Python 3.12 f-strings that reuse the outer quote. I wrote a token-level checker that does catch them (`research/fstring311_check.py`).
5. **[E]** I found an existing repo risk. `kallaway-research` (1,284 characters) and `kallaway-script` (1,116) have descriptions over the 1,024 limit, so their claude.ai upload zips would fail validation. Nothing in the build tools checks frontmatter today (`research/validate_skill_prototype.py` output).
6. **[I]** Mode detection is a script: `scripts/env_check.py` prints `MODE=CODE_LIVE | CODE_OFFLINE | CHAT_NET | CHAT_SEARCH`. NO_CODE is the fallback when Python cannot run at all. My prototype returned CODE_LIVE on this PC. Claude Code shells set `CLAUDECODE=1` **[E, observed in this session]**.
7. **[I]** The model ships as `model/weights.json` (numbers only) plus `scripts/tf_model.py` (math only). Claude fills a `candidates.json` with driver scores and reasons. The script validates it and computes the result, so the same numbers come out in Code and in Chat.
8. **[I]** Retraining reads YouTube Studio "Export current view" CSVs and a prediction log written at pick time. It uses **Engaged views**, because public "views" changed meaning on 24 Aug 2026 **[E]** (https://blog.youtube/inside-youtube/engaged-views-youtube-explained/). It shrinks toward the current weights and refuses to move driver weights below 12 logged long videos.
9. **[I]** Repo fit needs very little code. Add an optional `extra_skills` list to the NukeIt registry entry, change one line in `build_zip.py`, add one recipe to `build_snapshots.py`, and add a validator (warn by default). Older registries keep working because every new read uses `.get`.

---

## 1. What the official docs say

### 1a. Skill format (all surfaces)

| Fact | Label and source |
|---|---|
| Required fields: `name` and `description` | [E] https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview |
| `name`: at most 64 characters, a to z, 0 to 9 and hyphens only. No leading, trailing or double hyphen. Must match the folder name. Cannot contain "anthropic" or "claude" | [E] same page; https://agentskills.io/specification; https://claude.com/docs/skills/how-to |
| `description`: 1 to 1,024 characters, no XML tags, no `<` or `>`. Must say what the skill does and when to use it. Write it in the third person | [E] overview page; best practices https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; quick_validate.py https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/scripts/quick_validate.py |
| `compatibility`: optional, up to 500 characters (environment needs). `metadata`: map of strings | [E] agentskills.io/specification |
| Progressive loading: metadata about 100 tokens per skill, always loaded. SKILL.md body when triggered (under 5k tokens recommended). Reference files and scripts cost nothing until used, and only script output enters context | [E] overview page |
| Keep the SKILL.md body under 500 lines. Keep references one level deep. Give files over 100 lines a contents list. Use forward slashes. Scripts should "solve, don't defer" and document their constants | [E] best practices page |
| Folders: `scripts/`, `references/`, `assets/` (templates, lookup tables) | [E] agentskills.io/specification |
| Validate with `skills-ref validate ./skill` or `claude plugin validate` | [E] https://claude.com/docs/skills/how-to |
| Custom skills **do not sync between surfaces**. claude.ai, the API and Claude Code are each managed separately | [E] overview page |
| Never put API keys in a skill. For live data from a service, the docs point to a connector | [E] https://claude.com/docs/skills/how-to |

### 1b. Claude Code specifics

| Fact | Label and source |
|---|---|
| Skills live in `~/.claude/skills/` (personal) or `.claude/skills/` (project). Edits reload live | [E] https://code.claude.com/docs/en/skills |
| `${CLAUDE_SKILL_DIR}` is replaced with the skill folder. `!command` lines run before loading. **Both are Claude Code only.** They do not work in claude.ai chat | [E] same page; how-to page says "in chat on claude.ai, the skill's whole folder, scripts included, is copied into the code execution sandbox, so also keep the path readable relative to SKILL.md" |
| Skill listing: description plus `when_to_use` is capped at 1,536 characters. The listing budget is 1% of the context window, and the least-used skills lose their descriptions first | [E] same page, "Skill descriptions are cut short" |
| After compaction, Claude Code keeps only the first 5,000 tokens of each invoked skill (25,000 combined). So the key rules go at the top of SKILL.md | [E] same page, "Skill content lifecycle" |
| Skills enabled on claude.ai sync **down** into `~/.claude/skills/synced/`. A local skill with the same name wins `/name`, and the synced copy becomes `/anthropic-skills:name` | [E] same page |
| Claude Code has full network access, the same as any program on the PC | [E] overview page |

### 1c. claude.ai (Chat)

| Fact | Label and source |
|---|---|
| Upload path: Customize > Skills > "+" > "+ Create skill" > "Upload a skill" > ZIP. Skills are personal by default; Team and Enterprise can share them | [E] https://support.claude.com/en/articles/12512180-using-skills-in-claude (updated "this week") |
| The ZIP must hold the skill folder as its top level (`my-skill/SKILL.md`). A SKILL.md at the ZIP root is not recognised | [E] https://claude.com/docs/skills/how-to; https://support.claude.com/en/articles/12512198 |
| Plans: Free, Pro, Max, Ultra, Team and Enterprise. **Code execution must be on** (Settings > Capabilities; Enterprise owners turn it on in Organization settings) | [E] 12512180 |
| Network egress options: off; **package managers only (default)**; package managers plus specific domains; all domains. Team and Enterprise owners set this in Organization settings > Capabilities. Free, Pro, Max and Ultra users toggle "Allow network egress" in Settings | [E] https://support.claude.com/en/articles/12111783 (updated "over a week ago") |
| The sandbox makes .xlsx, .pptx, .docx, PDF, .csv, .md, .html and PNG charts. Files can be up to 30 MB. Files stay downloadable for the conversation | [E] 12111783 |
| API container for comparison: Python 3.11, 5 GiB RAM, 5 GiB disk, 1 CPU, no internet. Pre-installed: pandas, numpy, scipy, scikit-learn, statsmodels, matplotlib, reportlab, pypdf and others. **No requests, feedparser, yt-dlp or Playwright** | [E] https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool. [I] The claude.ai sandbox is not fully documented; assume it is similar |
| Web search: "+" > Web search (Team and Enterprise owners enable it first). In the new interface there is no toggle and Claude searches when it helps. **Search and fetch count toward usage limits** | [E] https://support.claude.com/en/articles/10684626-enabling-and-using-web-search (updated "this week") |
| Web fetch only opens URLs already seen in user messages, client tool results or earlier search or fetch results. It does not open URLs found only in the system prompt or in Claude's own output. Code execution output does not count. Content types: text, HTML and PDF only. URLs must be 250 characters or less | [E] https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool. [I] claude.ai likely works the same way, so Chat cannot fetch a Wikimedia JSON URL it built itself |
| Artifacts (including single-page sites) are on every plan and start private | [E] https://support.claude.com/en/articles/9487310 |
| API uploads: under 30 MB uncompressed, mounted at `/skills/{name}/` | [E] https://platform.claude.com/docs/en/build-with-claude/skills-guide |

### 1d. Conflicts I found

- **[E]** Description limit. The Help Center article 12512198 says "200 characters maximum". The spec, the platform docs, the claude.com how-to page and quick_validate.py all say 1,024. **[I]** Treat 1,024 as the hard cap and put every key trigger word in the first 200 characters. All 9 existing repo skills are over 200, and the user's README says they were built for claude.ai upload.
- **[E]** Article 12512198 describes an optional `dependencies` field. The Claude Code docs say uploads reject any key outside the 6. **[I]** Do not use `dependencies`.
- **[E]** The YouTube Help page 12220281 says "Beginning November 2026, YouTube public view counts on video watch pages incorporate co-views". Third-party coverage (for example https://ppc.land/youtube-estimates-three-tv-viewers-where-analytics-counted-one-device/) says co-views stay private. **[I]** Either way, raw view counts are less comparable across 2026, which is why retraining uses Engaged views.

## 2. This repo's skill system (what I read)

- **[E]** `.claude/skills/nukeit-research/SKILL.md`: frontmatter has only `name` and `description` (913 characters, single line). Its body opens with HARD RULES. Paths are written as `scripts/...`, which mean "inside this skill's folder". When the repo is not open, it uses snapshot references (`channel_memory_snapshot.md`). It also includes a "Topic Finder" mode A (60 to 90 minutes, with 3 independent checks on each pick's headline number).
- **[E]** `channels/skills_registry.json` has `zip_name`, `brain`, `kit` and `channels[]`. Each channel has `research`, `script`, `snapshot_recipes`, `copy_files` and example paths. There is **no field for a third skill**.
- **[E]** `build_zip.py` sets `SKILLS = [brain] + each channel's research and script`. It writes `skills/<name>/` plus `claude_ai_upload/<name>.zip` with fixed timestamps, and the zip name is fixed by user rule. I checked all 9 upload zips: the folder is at the top, paths use forward slashes, each has one SKILL.md, and sizes run from 100 to 708 KB (`research/inspect_zip.py`).
- **[E]** `build_snapshots.py` loops over the channels and stops if a research or script folder is missing. It copies the kit tools, runs recipes (`nukeit_memory`), handles `copy_files` (a `.md` copy gets a "Snapshot" comment), copies examples and the brain, and copies pattern files. **`copy_files` paths are relative to `.claude/skills/`, so they can already target a new skill folder with no code change.**
- **[E]** `tools/new_channel_skills.py` loads the whole registry, appends a channel and dumps the whole dictionary back, so unknown keys survive.
- **[E]** `deliverables/channel_skills_master_README.md` says "The 9 skills" in two places, and its install section covers claude.ai upload.
- **[E]** `Automations/BACKLOG.md` #7 (trend scan, pillar-only) rules: up to 10 topics; "No topic for today" when none fit; an auto-reject list. Its free stack prefers the YouTube Data API "because scraping YouTube pages gets blocked: it happened twice". PROJECT_HISTORY item 25 records IpBlocked and HTTP 429 after 3 videos.
- **[E]** Memory and house rules: we/our voice, a 10-year-old's English, no dashes, no emojis or icons, every number sourced, NOW and TIMELESS labelled, render at desktop and phone width, the user's "full strength, every time" rule, and an owner-proof repo (no typed paths; find the repo at run time).

## 3. YouTube Studio exports (for "learn from our own audience")

| Fact | Label and source |
|---|---|
| Path: YouTube Studio > **Insights** ("We've updated the Analytics page to the Insights page") > a report > **Advanced Mode** or See more > **Export current view** > choose a format. You can also use "Add comparison" | [E] https://support.google.com/youtube/answer/9717005 |
| "Downloaded reports are limited to 500 rows." The Reporting API is needed for more | [E] same page |
| Format choice: open in Google Sheets or download CSV. The CSV comes as a zip with `Chart data.csv`, `Table data.csv` and `Totals.csv` | [E, third party] https://www.freecodecamp.org/news/extract-youtube-analytics-data-and-analyze-in-python/ (26 Mar 2025). [I] Confirm on the first real export |
| `Table data.csv` columns (Content tab): Content (video id), Video title, Video publish time, Duration, Views, Watch time (hours), Subscribers, Average view duration, Impressions, Impressions click-through rate (%) | [E, third party] same tutorial |
| Metrics you can add, with Help definitions: Engaged views ("stayed to watch past the initial seconds, not including any loops"); Average view duration and Average percentage viewed ("among those who stayed to watch"); Stayed to watch (Shorts); Unique viewers; Views (Co-viewed) | [E] https://support.google.com/youtube/answer/12220281 |
| Impressions CTR: "Half of all channels and videos on YouTube have an impressions CTR that can range between 2% and 10%". Impressions on external sites and end screens are not counted. The traffic mix changes CTR | [E] https://support.google.com/youtube/answer/7628154 |
| Traffic sources: Browse features, YouTube search, Suggested videos, Shorts, Channel pages, Playlists, Notifications, End screens, External, Direct or unknown, and others | [E] https://support.google.com/youtube/answer/9314355 |
| From 24 Aug 2026, views count "from the first frame" in every format. The previous definition is now "engaged view" | [E] blog.youtube post dated 19 Aug 2026, link above |
| Data API default quota: 100 `search.list` calls a day in a separate bucket, plus 10,000 units for the rest. `videos.list` costs 1 unit | [E] https://developers.google.com/youtube/v3/determine_quota_cost |

**[I]** NukeIt has about 15 long videos and 167 Shorts **[E, `topic_finder/inputs/metrics.tsv`]**, so it fits under the 500-row limit. No OAuth is needed: the user exports by hand, and Claude never signs in.

---

## 4. Build spec

### 4.1 Folder layout (`.claude/skills/nukeit-topic-finder/`)

```
nukeit-topic-finder/
  SKILL.md                         about 250 to 300 lines, key rules in the first 40
  references/
    channel_card.md                niche, promise, 4 pillars with %, 5-question filter, auto-reject, 3 routes, cadence,
                                   hits and misses with views, competitor topic veins (source: Strategy 11 to 14 Nov 2026)
    scoring_rubric.md              12 drivers with 0 to 3 anchors and NukeIt examples, long-form and Shorts weights,
                                   gates G1 to G4, penalty, bands, confidence rule, a worked hand-scoring example (NO_CODE)
    timing_rules.md                agent 3 rules: peg types, day-2 test, points rule, lookup tables, GO NEWS / HOOK ONLY / SKIP
    saturation_check.md            agent 2 verdicts (OPEN GAP, CROWDED, HOT, SATURATED, DEAD) and how to run them per mode
    signal_recipes.md              Code: endpoints, pauses, caps. Chat: search query recipes in English, Tamil script and Tanglish
    peg_calendar.md                dated pegs for the next 90 days (rebuilt each quarter, "check dates" note)
    past_videos_snapshot.md        GENERATED: every NukeIt long video and Short (title, date, views, theme)
    do_not_pitch.md                GENERATED: backlog DO NOT PITCH, picked and reserve topics
    plain_words.md                 how to explain: natural frequencies ("8 in 10"), short sentences, banned jargon, templates
    candidates_schema.md           fields of candidates.json (what Claude writes, what the scorer checks)
    retrain_guide.md               Studio export steps, expected columns, what retrain changes, how to read its report
    model_card.md                  what the model is, training data, version history, known weak spots
  scripts/
    env_check.py                   mode check (prototype: research/env_check_prototype.py)
    collect_signals.py             Code or CHAT_NET: Trends RSS IN and IN-TN, Google News RSS ta and en, Wikimedia daily views,
                                   Reddit RSS; standard library; polite; cache; appends trend_history.jsonl
    youtube_supply.py              Code only: saturation check (Data API if YT_API_KEY is set, else yt-dlp flat search)
    tf_model.py                    pure math library: gates, driver score, timing probability, saturation, view range,
                                   confidence, plain-words reasons
    score_topics.py                CLI: validate candidates.json, score, write scored.json, append prediction_log.csv
    make_page.py                   scored.json to topics.html (and --pdf); house style enforced in code
    log_tool.py                    mark a pick as made (video id), add follow-up checks at +7 and +14 days
    retrain.py                     Studio CSVs plus prediction log to new weights.json and retrain_report.html
    selftest.py                    runs the bundled example offline and checks anchor cases
  model/
    weights.json                   all numbers, versioned (schema in 4.6)
    history/                       older weights for roll-back
  assets/
    page_template.html             CSS tokens from channels/nukeit/briefs/nukeit_topic_brief.html (--now, --time), light and dark
    candidates_example.json        a filled example (2 GO, 1 MAYBE, 2 dropped)
    prediction_log_template.csv
    sample_table_data.csv          small made-up Studio export for tests (marked SAMPLE)
  evals/
    evals.json                     5 cases (see 4.10)
```

**[I]** I kept the skill small, with no bundled brain, because Chat runs pay for every file Claude reads. Generated files are rebuilt by `build_snapshots.py` (see 4.9). Every reference is linked directly from SKILL.md, one level deep.

### 4.2 Frontmatter (verified: parses, description 876 characters, compatibility 246, no dashes, no angle brackets; `research/fm_final.py`)

```yaml
---
name: nukeit-topic-finder
description: Finds YouTube topics Tamil viewers will watch for NukeIt (Tamil Tanglish business and marketing explainers), predicts if each topic will still be wanted on publish day 1 to 2 weeks later, and explains why in very simple words. Uses live trends, news and Tamil YouTube supply in Claude Code, or web search plus a built-in offline scorer in Claude chat. Ends with a very short HTML page (PDF optional) of ranked GO, MAYBE and SKIP topics, or "No topic for today". Also learns from the channel's own YouTube Studio exports. Use when the user asks what NukeIt should make next, wants long-form or Shorts topic ideas, asks whether a trend will last, wants a topic scored or checked against the channel, or says "NukeIt-ku topic kudu", "indha week enna video podalam", "indha trend last aaguma", "Shorts idea venum". For deep research on a picked topic, hand off to nukeit-research.
compatibility: Claude Code with Python 3.10 or later (live signals need internet). Claude chat needs code execution (Python 3.11, standard library only) and web search; with no network it scores offline. No third-party packages and no API keys inside the skill.
metadata:
  version: "1.0.0"
  model_version: "2026-11-14.v1"
---
```

**[I]** Leave out `allowed-tools`. A pattern like `Bash(python3 *)` would approve any Python command, and the narrow form needs an install path that changes from PC to PC.

### 4.3 SKILL.md sections (names and contents)

1. `# NukeIt Topic Finder (v1, <date>)`: 3 lines on what it does.
2. `## 0. Rules that always apply`. These sit in the first 40 lines so they survive compaction:
   - topic filter and auto-reject;
   - "No topic for today" is a valid answer, so never pad the list;
   - never "sure": confidence is High, Medium or Low;
   - every number has a source and date;
   - label EVIDENCE or JUDGMENT in the details;
   - house style;
   - each GO pick's headline number gets 3 independent checks before it is shown (carried over from nukeit-research mode A);
   - full strength every time.
3. `## 1. Where am I running? (do this first)`: run env_check, then follow the mode table (4.4).
4. `## 2. What the user can ask`. A: find topics (default). B: score one topic. C: will this trend last? D: retrain with our Studio data. E: re-check earlier picks before publishing.
5. `## 3. Job A: find topics (checklist)`. Claude copies the checklist and ticks steps off:
   - S1. Load memory: live repo files when the repo is open, else `past_videos_snapshot.md` and `do_not_pitch.md`.
   - S2. Collect signals (by mode).
   - S3. Write 15 to 25 raw ideas from 3 lanes: news and trends with money inside; scheduled pegs in the next 2 to 6 weeks; timeless veins and sequels to proven hits.
   - S4. Hard filter.
   - S5. Fill `candidates.json` following `candidates_schema.md`: each driver score with a one-line reason, the timing inputs and the saturation result.
   - S6. Run `score_topics.py` and fix every error it prints (plan, validate, execute).
   - S7. Make 3 independent checks of each GO pick's headline number.
   - S8. Run `make_page.py`, look at the page at desktop and phone width (or say we could not), and reply in 5 short lines plus the file.
6. `## 4. Jobs B, C, E`: short versions of S5 to S8.
7. `## 5. Job D: retrain`: link to `retrain_guide.md`.
8. `## 6. Output rules`: the page shape (4.8) and links to `plain_words.md`.
9. `## 7. When things fail`: rate limits, 429, bot checks, no network, no Python, stale snapshot.
10. `## 8. Files in this skill`: one line each.

Path rule written in SKILL.md: "Run `python3 ${CLAUDE_SKILL_DIR}/scripts/<x>.py` (Windows: `python`). In Claude chat that placeholder is not filled in. There, run `scripts/<x>.py` from this skill's folder; find it with `find / -name env_check.py -path '*nukeit-topic-finder*' 2>/dev/null | head -1`."

### 4.4 Code mode and Chat mode

How Claude knows the mode **[I]**: `env_check.py` (standard library, always exits 0, never prints secrets) reports:
- the Python version and OS;
- the skill folder, and whether it is a `synced` copy;
- the repo root, found by walking up for `channels/skills_registry.json` (owner-proof);
- 3 probes with a 5 second timeout each (Trends RSS, Wikimedia, Google News RSS);
- whether yt-dlp is importable and whether `YT_API_KEY` and `TF_CONTACT` are set (yes or no only).

The Code signal is `CLAUDECODE=1` **[E, observed]** or a found repo. A Linux sandbox with no repo and no `CLAUDECODE` counts as Chat.

| MODE | Where | Signals | Scoring | Output |
|---|---|---|---|---|
| CODE_LIVE | Claude Code with internet | `collect_signals.py`, `youtube_supply.py`, and the WebSearch tool for news context and the 3 checks | `score_topics.py` | `make_page.py` into the repo (4.8); PDF through Playwright if installed |
| CODE_OFFLINE | Claude Code with no internet from Python | Cache if under 24 hours old; otherwise the WebSearch tool, as in Chat | same | same |
| CHAT_NET | claude.ai with egress open to the signal domains | `collect_signals.py` (never YouTube from the sandbox), plus web search | same | HTML file in the downloads folder, also shown as an HTML artifact |
| CHAT_SEARCH (the expected default) | claude.ai with "package managers only" | Web search recipes from `signal_recipes.md`; timing and saturation marked "rough", confidence lowered one step | same | same |
| NO_CODE | Python cannot run, or a script keeps failing | Web search | Hand scoring with the weight table and worked example in `scoring_rubric.md`. Say "scored by hand" | Write the page straight as an HTML artifact from the template layout |

Extra Chat details:
- **[I]** In CHAT_SEARCH, the skill may print one line of 2 or 3 Wikimedia pageview URLs and ask the user to paste it back. URLs in a user message become fetchable **[E, web fetch rules]**. Fetch accepts only text, HTML and PDF, so a JSON reply may be refused **[E]**. If that happens, skip it and keep "rough".
- **[I]** For users who want Chat to match Code: turn on egress to `trends.google.com`, `news.google.com`, `wikimedia.org` and `www.reddit.com` where their plan allows domain lists. Never add YouTube, because blocks are likely (section 5).

Code collectors (polite numbers, from agent 3 and tests):
- **[E]** Wikimedia gave HTTP 429 after about 8 to 10 calls a minute (agent 3), so pause 7 seconds, obey Retry-After and cap at 40 calls a run. Send a User-Agent of the form `nukeit-topic-finder/1.0 (contact: $TF_CONTACT)`. Policy: https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy. A missing or generic User-Agent can get 403, and tools with no contact "may be blocked". The contact must be a team address set by the user, not a personal email typed into the skill.
- **[E]** Reddit needs 10 seconds or more between calls, with a maximum of 4 a run (agent 3 got 429 at 3 seconds).
- **[I]** Trends RSS: 2 calls. Google News RSS: at most 15 queries, 3 seconds apart.
- YouTube: use the Data API when `YT_API_KEY` is set (100 searches a day **[E]**), else `python -m yt_dlp --flat-playlist "ytsearch40:..."` with 6 seconds or more between calls and at most 12 queries. Stop at the first 429 or "confirm you're not a bot" and write "saturation not checked" **[E, repo history item 25]**.
- **[I]** Trends RSS keeps no history, so every run appends to `trend_history.jsonl`. Day-2 shares then come from our own stored days.

### 4.5 Model files and Python rules

- **[I]** `model/weights.json`, one file holding:
  - `version`, `trained_on`, `n_rows`;
  - the long-form and Shorts driver weights (agent 2's table, adding to 100);
  - `penalty_generic` (5);
  - `bands` (70, 55, 40);
  - `score_to_multiple` (a, b, residual_sd);
  - `channel_medians` (long-form about 15K, recent about 43K, Shorts about 11K);
  - `veins` (FMCG, food and retail 1.91x; rise and fall 1.52x; autos 1.39x; local business earnings 1.24x; tech and startups 0.66x; "X vs Y" 0.65x **[E, task brief]**);
  - the timing points, calibration, lookup and rising-by-type tables (agent 3 section C);
  - saturation thresholds;
  - `provenance` for each block (E or I, plus source file).
- **[I]** Predicted views = channel median x exp(a + b x score) x vein^0.5. The page shows a range of exp(±1 residual SD), for example "likely 10K to 30K; our usual is 15K". Version 1 is fitted on the 9 long videos agent 2 scored after the fact, so `model_card.md` marks it "rough, n = 9, scored knowing outcomes".
- **[I]** `tf_model.py` imports only `math`, `json`, `csv`, `statistics` and `datetime`. Claude writes the judgment (driver scores with reasons); the script does all the arithmetic and refuses missing fields. That is the "plan, validate, execute" pattern **[E, best practices]**.
- **[I]** `selftest.py` anchor cases:
  - IPL business, Pepsi family and Who Runs India rank above NEET, RTE and the Jana Nayagan forecast;
  - a policy topic fails G2;
  - a trend at 10% of peak on day 2 gets "SKIP NEWS ANGLE".
  A retrain is rejected if any anchor breaks.
- **[E]** Python rules: syntax must be valid for 3.11, and the build checks with `ast.parse(feature_version=(3, 11))` plus `fstring311_check.py`. Wrap stdout in UTF-8 like `make_brief.py`. Every network call has a timeout and a cache. Optional modules (yt_dlp, playwright) are imported inside `try` blocks only.

### 4.6 Prediction log and "retrain with my audience data"

> **Update, 14 Nov 2026 (skill build step 3).** The retrain that shipped follows lead decision 5 and the `retrain` block in the skill's `model/weights.json` (audit 2), not items 3 and 4 below where they differ: the target is the training target (ln of views over the median of the same channel's 20 nearest uploads, the video excluded), all 38 features, negative terms allowed, and lambda from 1 to 10,000 on the standardised scale. Items 5 (side models) and 6 (timing table updates) are not built yet. See the skill's `references/retrain_guide.md`, section 9.

1. **[I]** Every scored topic goes into `prediction_log.csv` at pick time:
   - identity: run date, topic id, working title, format, pillar, route, vein, NOW or TIMELESS;
   - scores: D1 to D12, gates, score, P(still wanted at +7 and +14 days), saturation, predicted low, mid and high, confidence, verdict, model_version;
   - filled in later: picked, video_id, publish_date.

   This avoids hindsight bias, the weak spot of version 1.
2. **[I]** The user exports from Studio > Insights > Advanced mode > Content: once for long videos and once for Shorts, date range Lifetime. Add Engaged views, Impressions, Impressions CTR, Average view duration, Average percentage viewed, Subscribers and Watch time. Then Export current view > CSV. The Studio language must be English so the headers match. Optionally export the Traffic source table too.
   - In Code, save to `channels/nukeit/data/studio_exports/<YYYY-MM-DD>/`. The repo is private; these files never leave it.
   - In Chat, upload the CSVs to the conversation.
3. `retrain.py --studio <csv>... --log prediction_log.csv`:
   - join on the Content column (video id); skip a "Total" row; read "H:MM:SS" durations and commas in numbers;
   - keep videos 28 days old or more;
   - target y = ln(engaged views / the channel median for the same age bucket: 28 to 90 days, 90 to 365, 365 or more). Engaged views because of the 24 Aug 2026 change **[E]**.
4. **[I]** The fit is ridge regression toward the current weights: w = (XᵀX + λI)⁻¹(Xᵀy + λw0). That is a 13 by 13 solve by Gauss-Jordan in pure Python, with λ chosen by leave-one-out from {1, 3, 10, 30, 100}. Guards:
   - with fewer than 12 logged long rows, only the intercept, medians and residual SD change;
   - no weight moves more than 30% per retrain, and weights stay at 0 or above;
   - the change is kept only if leave-one-out error improves by 5% or more and all anchors pass;
   - the old file goes to `model/history/`.
5. **[I]** Side models give the "why" sentences once there are 12 or more rows. CTR is fitted on the click drivers (D1, D2, D3, D5, D6) and Average percentage viewed on the watch drivers (D1, D4, D10). This lets the page say, for example, "people will click, but many may leave early".
6. **[I]** Timing tables: at +7 and +14 days, `log_tool.py --followup` measures the real interest (Code). Each table cell is updated as a Beta-binomial with prior strength 20, and the run reports a monthly Brier score.
7. Where the new weights end up:
   - **[I]** Code writes `model/weights.json` in the repo skill (the master copy), then the user commits, pushes and runs the build.
   - **[I]** Chat cannot change an installed skill, so it hands back `weights_<date>.json` and the updated log to download. `score_topics.py --weights <file>` uses an uploaded file. To make it stick, bring the file to Code or re-upload the zip.

### 4.7 Where things are saved in Code mode **[I]**

- `channels/nukeit/research/topic_finder/<YYYY-MM-DD>/`: `signals.json`, `candidates.json`, `scored.json`.
- `channels/nukeit/research/topic_finder/prediction_log.csv` and `trend_history.jsonl`.
- `channels/nukeit/briefs/topic_finder/<YYYY-MM-DD>_topics.html` (and `.pdf`).
- `channels/nukeit/research/topic_finder/cache/`, which goes in `.gitignore`.

### 4.8 The output page (both modes)

Shape **[I]**: at most 3 phone screens.

- **Top:** "NukeIt topics, 14 Nov 2026" and one line: "2 to make now, 1 timeless. Checked 14 Nov 2026. Model v1."
- **Empty run:** a centred "No topic for today", one reason, and the next scheduled peg.
- **Cards:** up to 3 long-form cards plus a compact Shorts list (up to 4). Each card has:
  - a working title in NukeIt's own templates;
  - labels: GO or MAYBE, NOW ("publish by 28 Nov") or TIMELESS, the pillar and the format;
  - "Why Tamil people will watch": 3 short points, taken from the top 3 drivers;
  - "Still wanted on <publish date>?": one line with a natural frequency, for example "about 8 in 10 trends like this were still wanted 2 weeks later";
  - "Who profits": one line;
  - "Likely views": a range, our usual number and High, Medium or Low;
  - "Careful": one line;
  - 2 to 4 source links with dates;
  - a closed "Details" box with the driver scores and the EVIDENCE or JUDGMENT labels.
- **Footer:** "Also checked", one line per dropped topic with the reason.

Style rules:
- **[E, repo]** We/our voice, 10-year-old English, no em or en dashes (`make_page.py` strips them like `make_brief.py`'s `clean()`), no emojis or icons, CSS tokens from `nukeit_topic_brief.html`, light and dark, phone width, every number linked.
- **[I]** No jargon such as CTR, AUC or half-life. Sentences of 15 words or less. Indian number words (lakh, crore). System fonts, so the page works offline and inside artifacts.

PDF (optional):
- **[E]** Code: `--pdf` follows the existing `make_brief.py` chain: Python Playwright, then Node Playwright, then "open and print to PDF".
- **[I]** Chat: give the HTML and suggest the browser's print to PDF. Use reportlab only for Roman-script pages. ReportLab's Indic shaping is only experimental (4.4.0, Apr 2025; https://pairlist2.pair.net/pipermail/reportlab-users/2025-April/012355.html) and the sandbox version is unknown, so Tamil script could render wrong.

### 4.9 Registering it in the repo (exact changes)

1. Create `.claude/skills/nukeit-topic-finder/` with the layout in 4.1.
2. `channels/skills_registry.json`, NukeIt entry only:
   ```json
   "extra_skills": ["nukeit-topic-finder"],
   "snapshot_recipes": ["nukeit_memory", "nukeit_topic_memory"]
   ```
   Do not change `zip_name` (user rule: same zip name every time) and do not add anything to `kit`.
3. `docs/skill_build_log/master_v2/build_snapshots.py`:
   - inside the channel loop, after the research and script check, add:
     ```python
     for sk in ch.get('extra_skills', []):
         if not os.path.isdir(os.path.join(S, sk)):
             raise SystemExit(f'Registered skill folder missing: .claude/skills/{sk}')
     ```
   - add `recipe_nukeit_topic_memory()`. It writes `nukeit-topic-finder/references/past_videos_snapshot.md` from the newest `Strategy/nukeit/*/data/nukeit_diagnosis/longform_exact_*.csv` and `shorts_timeline_*.csv` (found by glob, so new dated strategy folders work) plus `channels/nukeit/data/shorts.json`. It writes `references/do_not_pitch.md` from `section(read('channels/nukeit/research/longform_topic_backlog.md'), '## 2. Long-form: backups, reserves, dropped and do-not-pitch')` plus section 1.
   - add `'nukeit_topic_memory': recipe_nukeit_topic_memory` to `RECIPES`. Steps 2 to 4 (examples, brain, pattern files) stay research and script only.
4. `docs/skill_build_log/master_v2/build_zip.py`, line 13:
   ```python
   SKILLS = [REG['brain']] + [x for ch in REG['channels'] for x in (ch['research'], ch['script'], *ch.get('extra_skills', []))]
   ```
   Before writing the zip, call `validate_skills.py` and print every problem. It blocks only with `--strict`, so today's kallaway skills do not break the build.
5. New `docs/skill_build_log/master_v2/validate_skills.py`, built from `research/validate_skill_prototype.py` plus `research/fstring311_check.py`. It checks the 6 keys, name equals folder, description 1 to 1,024 characters (warn over 200), no angle brackets, compatibility of 500 or less, body under 500 lines, Python 3.11 syntax and standard-library imports.
6. `deliverables/channel_skills_master_README.md`: change "9 skills" to "10 skills" in both places, add a `nukeit-topic-finder` row, and add install notes. For Chat: upload `claude_ai_upload/nukeit-topic-finder.zip`, keep web search on, and optionally allow the 4 domains. Keep both installs on the same version.
7. `.claude/skills/nukeit-research/SKILL.md`:
   - description: replace the Topic Finder sentence with "Topic picking lives in nukeit-topic-finder; this skill's Topic Finder mode is the fallback when that skill is not installed", and move the topic trigger phrases ("NukeIt-ku topic kudu", "reel idea venum") to the new skill so the two skills do not compete;
   - section 0, row A: "use nukeit-topic-finder if installed; else section 1";
   - section 1, first line: the same pointer. Delete nothing.
8. No change to `tools/skill_kit/` or `tools/new_channel_skills.py` (checked: unknown registry keys survive).
9. Docs and housekeeping:
   - `CLAUDE.md` (the skills line near line 63) and the `docs/MASTER_GUIDE.md` tree: one line each;
   - `docs/PROJECT_HISTORY.md`: a dated entry;
   - `Automations/BACKLOG.md` #7: "engine: nukeit-topic-finder; the scheduled task is still not built";
   - `channels/nukeit/README.md`: where runs are saved;
   - `.gitignore`: the cache folder;
   - memory notes (docs/claude_memory master copy and local);
   - then the chat copy, commit and push, per the repo rules.
10. Separate, needs the user's yes: shorten the `kallaway-research` and `kallaway-script` descriptions to 1,024 or less, then make `--strict` the default.

### 4.10 Tests and evals

**[I]** `evals/evals.json` in skill-creator format, with 5 cases:
1. Code: "NukeIt-ku indha week topic kudu". Expect env_check, pauses obeyed, at most 3 long cards, labels, a page saved, 3 checks per GO pick.
2. Chat with no network: "will <trend> last 2 weeks?". Expect CHAT_SEARCH, no repeated blocked fetches, a "rough" timing answer.
3. A policy trap (NEET protest). Expect a G2 fail and a who-profits alternative or "No topic for today".
4. Retrain on `sample_table_data.csv`. Expect the "fewer than 12 rows, only medians updated" path.
5. NO_CODE. Expect hand scoring and the "scored by hand" label.

Before the user's first claude.ai upload: run `selftest.py`, run the validator, unzip and copy the skill outside the repo to run it once, and test on Haiku, Sonnet and Opus **[E, best practices checklist]**.

## 5. Limits and risks

| Risk | Label and evidence | What we do |
|---|---|---|
| Upload rejected because of a wrong key or a long description | [E] 6-key rule; kallaway descriptions at 1,284 and 1,116 | Validator in the build; frontmatter in 4.2 already checked |
| Help Center says 200 characters, other docs say 1,024 | [E] 1d | Key words in the first 200 characters |
| `${CLAUDE_SKILL_DIR}` and `!` lines do nothing in Chat | [E] Claude Code docs | Relative paths plus the find fallback (4.2) |
| Sandbox Python 3.11 vs 3.14 on the user's PC; 3.12 f-strings pass `ast` | [E] my tests | `fstring311_check.py` in the build |
| No internet in the Chat sandbox; web fetch URL rules; no JSON fetch | [E] 1c | CHAT_SEARCH mode, "rough" labels, lower confidence |
| YouTube blocks (IpBlocked, 429 after 3 videos, bot checks on GitHub servers) | [E] PROJECT_HISTORY item 25 | Data API key first, at most 12 slow searches, stop on the first block; never from the Chat sandbox |
| Wikimedia 429 at about 8 to 10 a minute; User-Agent policy | [E] agent 3; Wikimedia policy | 7 second pauses, Retry-After, contact through `TF_CONTACT` |
| Google RSS feeds are unofficial and keep no history | [E] agent 3; [I] the format may change | Parse defensively; keep our own daily history |
| Token use and usage limits | [E] search and fetch count toward limits. [I] Estimate: Chat run about 70K to 110K tokens (10 to 15 searches plus 9 checks); Code about 40K to 70K | Scripts print compact summaries; references read only at the step that needs them |
| Listing budget: the user has about 100 skills installed, and descriptions of rarely used skills get dropped | [E] Claude Code docs (1% budget) | Key words first; `/nukeit-topic-finder` always works |
| Duplicate synced copy in Code (`/anthropic-skills:nukeit-topic-finder`) can go stale | [E] sync rules | env_check prints the version and warns when running from `synced/` |
| Stale snapshot in Chat | [I] | env_check warns when the snapshot is over 30 days old; the page shows the snapshot date |
| Overfitting and hindsight bias (n = 9 scored after the fact) | [E] agent 2 caveat | Pre-registered log, minimum 12 rows, shrinkage, anchors, roll-back |
| View counts changed meaning (24 Aug 2026, co-view note) | [E] blog.youtube; Help page 12220281 | Use Engaged views |
| Studio export quirks: 500-row cap, translated headers, Total row, "H:MM:SS" durations | [E] 500 rows. [I] the rest | English Studio language; a tolerant parser |
| Tamil script in PDF | [I] plus the ReportLab note | HTML first, browser print to PDF |
| Privacy | [I] | Studio files stay in the private repo; the skill never handles sign-in; no personal email in the User-Agent |

## 6. Files I saved (all under the topic_finder work folder)

- `<work folder>/research/packaging_notes.json`: running notes with every URL, fact and test.
- `<work folder>/research/validate_skill_prototype.py`: the validator; its output is in section 0, point 5.
- `<work folder>/research/fstring311_check.py`: the Python 3.12 f-string catcher.
- `<work folder>/research/env_check_prototype.py`: the mode check; returned CODE_LIVE.
- `<work folder>/research/stdlib_probe.py`: standard-library fetch test (3 x HTTP 200).
- `<work folder>/research/inspect_zip.py`: upload zip shape check.
- `<work folder>/research/fm_final.py`: frontmatter length check.

Nothing in the repo was changed, and no git command was run.