# NukeIt topic finder research (2026-11-14)

- **Scope:** nukeit
- **Status:** Current
- **Asked by / for:** the user (content strategist), for the NukeIt team. Built as the `nukeit-topic-finder` skill for Claude Code and Claude chat.

## The question

How do we pick NukeIt topics that Tamil viewers will really watch, on all 3 routes (Tamil Nadu, India to Tamil, World to Tamil), and know whether a trending topic will still be wanted when our video comes out 1 to 2 weeks later? Can a prediction model help, and how honest can we be about it?

## The answer in short

- **What we built:** the skill [`nukeit-topic-finder`](../../../.claude/skills/nukeit-topic-finder/SKILL.md). Every idea goes through 7 ranking steps: fit, gates (fit, safety, data, format), timing, saturation on Tamil YouTube, demand proof, value and scope, and a psychology score. The result is a very short page: at most 3 long cards and 4 Shorts, each with why it will work, the curiosity point, what viewers get, whether it is still hot on publish day, whether there is enough for a 10 to 15 minute video, likely views and one careful line. All sources sit at the end. If nothing passes, the page says "No topic for today". See [`example_topics_page_2026-11-14.html`](example_topics_page_2026-11-14.html) (made-up example data, marked EXAMPLE).
- **Why it is built this way:** our own videos show that a "who profits" story on a thing Tamils buy, use or love, not a debate or a forecast, is what hits (median 82,778 views against 10,520 for the rest; report 01). The psychology research gives the 12 drivers, gates and viewer values (report 02). The timing study shows most news dies within days, so news is a hook, not the video (report 03). The listening study shows what Tamil viewers ask for and punish (report 04). Report 05 is the build plan for Claude Code and Claude chat.
- **The honest model result, in plain words:**
  - Judging a topic idea predicts views only a little. Thumbnail, title, timing, the host's telling and luck decide most of it.
  - **Timing is the strong piece.** How much interest is left 2 days after a trend's peak told a lasting trend from a fading one about 84 times in 100, on months the study never saw.
  - **The psychology score sorts the good topics, but the evidence is mixed.** On business channels its top fifth passed our pre-set upside rule: 34 in 100 of its top-fifth ideas became big hits (2x their channel's usual), against 23 in 100 overall. On the newest videos it ranked ideas no better than a coin (46 in 100 pairs), and the views model's top fifth did better there, though none of that is significant. Our own logged videos will decide.
  - **The views model barely beats a coin.** It picks the better of two ideas 53 times in 100 (a coin gets 50). It only gives a likely-views range, never "likely hit", and every long idea gets confidence Low for now.
  - It cannot spot flops: every idea gets about 19 in 100.
  - **Our own videos will settle it.** Every scored topic is logged before we publish; after 12 logged long videos, a retrain checks which score did better. That rule was fixed on 14 Nov 2026, before any result came in.

## Files

| File | What it is |
|---|---|
| [`example_topics_page_2026-11-14.html`](example_topics_page_2026-11-14.html) | What the user gets: the skill's page on its bundled example (1 GO, 2 MAYBE, 2 dropped; one MAYBE because its primary source is not read yet; made-up timing inputs, marked EXAMPLE; rebuilt 15 Nov 2026 with the current `make_page.py`) |
| [`../../../channels/nukeit/briefs/topic_finder/2026-11-14_topics.html`](../../../channels/nukeit/briefs/topic_finder/2026-11-14_topics.html) | The first real run's page (14 Nov 2026 run, re-scored blind with scorer offsets on 15 Nov 2026) |
| [`research/01_our_videos.md`](research/01_our_videos.md) | Report 01: every NukeIt long video and Short decoded for topic choice; scope test; DO NOT PITCH; gaps |
| [`research/02_psychology_algorithm.md`](research/02_psychology_algorithm.md) | Report 02: why people click, watch and share; 12 drivers, 4 gates, 12 viewer values, saturation, sit test |
| [`research/03_trend_timing.md`](research/03_trend_timing.md) | Report 03: will a trend still be wanted 1 to 2 weeks later; tables and dated pegs |
| [`research/04_listening.md`](research/04_listening.md) | Report 04: 4,008 Tamil YouTube comments, Reddit and news; the 25 themes; what viewers reward and punish |
| [`research/05_packaging.md`](research/05_packaging.md) | Report 05: one skill for Claude Code and Claude chat; the build spec (section 4.6 carries an update note) |
| [`model/m3_backtest.md`](model/m3_backtest.md) | Model report v1.0 (first back-test) |
| [`model/m4_after_audit.md`](model/m4_after_audit.md) | Model report v1.1 (after audit 1) |
| [`model/m5_v12.md`](model/m5_v12.md) | Model report v1.2 (after audit 2): the shipped model |
| [`model/audit1.json`](model/audit1.json), [`model/audit2.json`](model/audit2.json) | The two independent audits of the model |
| [`model/kit/`](model/kit/) | Everything to rebuild the model: `train.py`, `tf_model_proto.py`, `weights_v1.json`, `backtest_results.json`, `code/build_tables.py`, `code/check_tables.py`, `data/` (train and blind tables, labels merged, predictions, retrain reference), `labels/` (3 labeller batches), `blind/` (the blind batches and the rubric) |
| [`model/inputs/`](model/inputs/), [`model/research/trend_study/`](model/research/trend_study/) | The files `train.py` reads from outside `kit/`: our long-video and Shorts counts of 11 Nov 2026 (copies of the growth-strategy data) and report 03's timing tables |
| [`data/nukeit_shorts_codes_2026-11-11.tsv`](data/nukeit_shorts_codes_2026-11-11.tsv) | Report 01's hand codes for all 167 Shorts (place, pillar, value type, mass object, theme), keyed by video id |
| [`data/nukeit_longform_decode_2026-11-14.csv`](data/nukeit_longform_decode_2026-11-14.csv) | Report 01's decode of every long video (route, pillar, value, curiosity engine), keyed by video id |
| [`work_archive/`](work_archive/) | Every raw work file of the build, kept so nothing stays only on the computer: the competitor pool and the other raw research data, model work, tests, every review report, the workflow scripts and results, every agent's chat as markdown, and the saved tool outputs. Private paths are cleaned; see its README for what is left out and why (15 Nov 2026) |
| [`build_log/`](build_log/) | How the skill was tested and fixed, in order: the live test of 14 Nov (`01`), review round 1 and its fixes (`02`, `03`), review round 2 and its fixes (`04`, `05`), the independent check of those fixes (`06`), the final fixes (`07`), the confirmation that passed (`08`), the first test inside claude.ai (`09`), then version 1.0.1: four reviews (`10` to `13`), the fixes with the claude.ai retest (`14`), a full find-topics run on 1.0.1 in claude.ai (`15`), version 1.0.2 with its review and claude.ai run (`16`, `17`), a live Claude Code run on 1.0.2 with its check, fix and confirmation (`18` to `22`), version 1.0.3 with the Reddit and Instagram APIs and its review (`23`, `24`), and the three-week topics for Prabha (`25`). Each review lists every ask from the user's request and whether it is met. Local paths are replaced with `<work folder>`, `<repo>` and similar labels |

The skill itself: [`.claude/skills/nukeit-topic-finder/`](../../../.claude/skills/nukeit-topic-finder/). Its plain-words model card is [`references/model_card.md`](../../../.claude/skills/nukeit-topic-finder/references/model_card.md). The two data files above feed `references/past_videos_snapshot.md` through `docs/skill_build_log/master_v2/build_snapshots.py`.

## How it was made

- **Data pulled 11 Nov 2026** (yt-dlp): NukeIt's 15 long videos and 167 Shorts; 8,183 long videos from 30 Tamil channels (the competitor pool). Fresh numbers for some videos on 14 Nov 2026.
- **Research, 14 Nov 2026,** one agent at a time: report 01 (our videos), 02 (psychology and the algorithm, with a keyword scan of 8,183 videos and a YouTube saturation test), 03 (223 random India Wikipedia spikes, Apr to Oct 2026, plus Tamil and business events and a Tamil YouTube lag check), 04 (39 videos, 4,008 comments, 12 Reddit feeds, 6 news feeds), 05 (official skill docs and tests).
- **Model, 14 Nov 2026:** 845 competitor long videos from 28 channels, scored blind from titles by 3 labellers; three honest tests (leave-channel-out, time split, both); two independent audits; v1.2 shipped. `train.py` was run twice with byte-identical outputs.
- **Skill, 14 Nov 2026:** 10 scripts plus a shared helper, Python 3.11 syntax and standard library only; `selftest.py` passed 76 of 76 checks; live smoke tests of signals, comments and supply ran with polite caps. Three review and fix rounds on 15 Nov 2026 (`selftest.py` now 130 checks; scorer calibration for Claude Opus 5.5; a GO now needs a primary source we have read, and comments count only real viewers). Last wording fixes on today's page the same day: the bank card's 45% is for loan companies, and the A2B deal is agreed, not closed. The confirmation run passed with no high or medium issue left (`build_log/08_confirm.json`).
- **claude.ai test, 15 Nov 2026:** the skill was uploaded to the user's claude.ai account and run from the words "NukeIt-ku indha week topic kudu". It started by itself, ran on Python 3.12.3 in the CHAT_SEARCH mode, and gave 4 MAYBE topics and 3 drops in about 10 minutes. It found 2 medium problems: a deal's stage was overclaimed in a title, and there is no scorer calibration in Chat (`build_log/09_claude_ai_test.md`).
- **Version 1.0.1, 15 Nov 2026:** every idea now sets `value.stage`, and the scorer checks our words against it. The Opus 5.5 scorer offsets ship inside the skill, source labels are fixed, and the Chat reply is shorter. Four independent reviews, one at a time, shaped the stage check. `selftest.py` has 144 checks. The retest in claude.ai wrote "Is Taking Control of A2B" for the agreed deal and used the offsets (`build_log/14_v101_fixes_and_retest.md`). A full find-topics run on 1.0.1 gave 5 MAYBE topics, with Jio Prime's ₹300 price lock as the top pick. The deal wording and offsets worked, but the run hit claude.ai's tool limit for one reply before attaching the log (`build_log/15_claude_ai_find_topics_v101.md`).
- **Version 1.0.2, 15 Nov 2026:** fewer tool calls in Claude chat. `brief.py` prints the references in 5 parts, and `score_topics.py --page` scores and builds the page in one command. SKILL.md gains Chat rules. The next claude.ai run finished in one reply with about 22 tool calls (down from about 52) and attached all 4 files (`build_log/17_v102_fewer_tool_calls.md`).
- **Live Claude Code run on 1.0.2, 15 Nov 2026:** CODE_LIVE, with live YouTube counts, 509 fresh comments and Wikipedia curves. It gave 1 GO, "Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow" (RBI minutes read), plus 6 MAYBE and 3 drops. An independent check found 5 medium issues in the MAYBE cards and the evidence; all were fixed and confirmed. Page: [`../../../channels/nukeit/briefs/topic_finder/2026-11-15_topics.html`](../../../channels/nukeit/briefs/topic_finder/2026-11-15_topics.html); log: `build_log/22_live_code_run_15nov.md`.
- **Topics for Prabha, three weeks ahead, 15 Nov 2026:** a CODE_LIVE run with `lead_days` 21 in its own run folder, then one fact check. 6 picks: Tata (GO), Loan vs FD (GO), Jio, Surf Excel Short, Namakkal eggs Short and the IPL auction as the one trending topic (all MAYBE until the Tamil YouTube count). PDF: [`../../../channels/nukeit/briefs/topic_finder/2026-11-15_prabha_topics_for_6_dec.pdf`](../../../channels/nukeit/briefs/topic_finder/2026-11-15_prabha_topics_for_6_dec.pdf); log: `build_log/25_prabha_3week_topics.md`.

## How to rerun

- **The skill's checks:** `python -X utf8 .claude/skills/nukeit-topic-finder/scripts/selftest.py` (offline, a few seconds).
- **The model's self-check:** in `model/kit/`, `python -X utf8 tf_model_proto.py --selfcheck` (standard library only).
- **The full model:** run `python -X utf8 train.py` in `model/kit/`. It reads `../inputs/` and `../research/trend_study/` (both kept here), needs numpy, pandas, scipy and scikit-learn, takes about 2 minutes, and rewrites `weights_v1.json`, `backtest_results.json` and the files in `data/`. Run it on a copy of the `model/` folder if you only want to check. Checked on 14 Nov 2026: a copy of this folder ran in 94 seconds and gave byte-identical `weights_v1.json`, `backtest_results.json` and data files.
- **The tables before training:** `code/build_tables.py` also needs the competitor pool `tamil_longform_all.csv` and report 02's `driver_scan.py`. Since 15 Nov 2026 both are kept in `work_archive/scratch/topic_finder/research/`. Its outputs (`data/train_table.csv`, `data/shorts_table.csv`, `data/blind_key.csv`, `blind/`) are kept too.
- **Paths inside the reports** that start with `<work folder>/` point to the build session's temporary work folder (not kept). Read `research/reports/` there as `research/` here, `model/reports/` as `model/`, and `model/` files as `model/kit/`.

## Limits

- Small samples: business-channel results rest on 417 videos from 14 channels; newest-video tests on 93; our own checks on 15 long videos.
- Labels come from titles, scored by Claude models; the rubric is reliable, not proven valid.
- Wikipedia measures people looking things up, not YouTube demand, and decays slower than social media buzz.
- Instagram Tamil comments were not read (Apify is paid; it was not available). The skill asks the user before any paid run.
- Python 3.11 has not been run for real. The syntax checks pass, every script ran on Python 3.14, and the Chat run in claude.ai used Python 3.12.3 (15 Nov 2026).
- In claude.ai every idea ends as MAYBE, because Chat cannot count Tamil YouTube videos. The GO call needs Claude Code's `youtube_supply.py`.
- The saturation thresholds and the DEAD rule are first guesses; the timing tables are not retrained automatically yet.

## Next

- Use the skill for the next topic runs, and mark every video we make with `log_tool.py --pick`, so the prediction log fills up.
- After 12 logged long videos: retrain with YouTube Studio exports (the skill's `references/retrain_guide.md`) and settle the psychology score against the views model by the rule fixed on 14 Nov 2026.
- Automations backlog #7 (the daily trend scan) can use this skill as its engine; the scheduled task is not built ([`../../../Automations/BACKLOG.md`](../../../Automations/BACKLOG.md)).
