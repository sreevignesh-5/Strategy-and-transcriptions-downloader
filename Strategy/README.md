# Strategy

All our strategy work lives here. When we do strategy work, **only this folder grows**.

## What goes here

- Channel growth strategies: positioning, niche, content pillars, formats, what to make and why.
- Competitor and market research done for a strategy.
- Expert playbooks and the evidence behind a strategy decision.
- Strategy pages (HTML) we share with the team.

## What does NOT go here

| It is... | It goes in |
|---|---|
| How we carry out a strategy: execution plans, weekly rhythm, checklists, team roles, SOPs | [`../Operations/`](../Operations/) |
| A content automation (a script or job that runs by itself) | [`../Automations/`](../Automations/) |
| Channel raw material: transcripts, briefs, scripts, channel numbers | [`../channels/<channel>/`](../channels/) |

## How to add a new strategy

1. Copy [`_template/`](_template/) to `<scope>/<YYYY-MM-DD>_<short-name>/`.
   - `<scope>` is the channel folder name (for example `nukeit`), or `general` for work that is not about one channel.
2. Fill in its `README.md`: the question, the answer in a few points, the files, the sources, the status.
3. Inside that folder:
   - the strategy pages (HTML) sit at the top;
   - `research/`: our research notes and reports;
   - `data/`: the numbers behind the strategy (tables, small JSON);
   - `sources/`: third-party material kept exactly as captured (transcripts, chats, documents).
4. Add one row to the index below.
5. Never rewrite an old strategy to change its meaning. Make a new dated folder, and set the old one's status to "Replaced by <new folder>".

## Rules

- **Links are relative** (for example `../Operations/`), never `https://github.com/<owner>/...`. Then everything keeps working if the repo is renamed, moved to a new owner or cloned to another computer.
- Every number has a source. Say what is evidence and what is our judgement.
- House style from [`../CLAUDE.md`](../CLAUDE.md): short points, "we/our" voice, no em or en dashes, no emojis in page layouts.
- No secrets, no media files (audio or video), nothing over 50 MB.

## Keep it complete (every time we add something)

1. Copy `_template/` and fill every part of the new README. No blanks.
2. Add one row to the index below.
3. Add a dated entry to [`../docs/PROJECT_HISTORY.md`](../docs/PROJECT_HISTORY.md).
4. If it changes how we work, update [`../docs/claude_memory/`](../docs/claude_memory/) and the local memory copy.
5. Refresh the chat copy (`python tools/export_chat.py`), then commit and push.

## Index

| Date | Scope | Strategy | Status | Folder |
|---|---|---|---|---|
| 2026-11-11 | nukeit | Growth plan from start to end (YOU vs DELEGATE actions) and competitor map (17 Tamil + 10 English channels). Short founder version added on 14 Nov 2026 (`NukeIt_6_Month_Strategy.html`) | Current | [`nukeit/2026-11-11_growth-strategy/`](nukeit/2026-11-11_growth-strategy/) |
| 2026-11-14 | nukeit | Topic finder research: our videos decoded, viewer psychology, trend timing, audience listening, the prediction model (v1.2, two audits) and the build plan behind the `nukeit-topic-finder` skill | Current | [`nukeit/2026-11-14_topic-finder-research/`](nukeit/2026-11-14_topic-finder-research/) |

## Earlier strategy work (made before this folder existed)

These stay where they are, because the channel skills read them from these paths:

- NukeIt master decode: [`../channels/nukeit/research/strategy_decode/MASTER_DECODE.md`](../channels/nukeit/research/strategy_decode/MASTER_DECODE.md)
- NukeIt topic selection method: [`../channels/nukeit/playbook/topic_selection_method.md`](../channels/nukeit/playbook/topic_selection_method.md)
- Epaphra decode: [`../channels/epaphraa/research/strategy_decode/`](../channels/epaphraa/research/strategy_decode/)
- Kallaway decode: [`../channels/kallaway/research/strategy_decode/MASTER_DECODE.md`](../channels/kallaway/research/strategy_decode/MASTER_DECODE.md)
- Think School findings: [`../channels/thinkschool/findings.md`](../channels/thinkschool/findings.md)
- The strategy brain framework: [`../docs/strategy_brain_framework.md`](../docs/strategy_brain_framework.md)
