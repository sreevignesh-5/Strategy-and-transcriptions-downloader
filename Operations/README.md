# Operations

Execution plans and operational plans live here. It grows when we turn a strategy into day-to-day work.

## What goes here

- **Execution plans** that carry out a strategy (90-day plans, launch plans, series plans).
- **Operating rhythm:** weekly calendars, publishing slots, review meetings.
- **Checklists and SOPs** (the fixed steps for a repeated job, for example the upload checklist).
- **Team:** roles, who owns what, hiring plans, briefs for editors and designers.
- **Trackers:** who does what by when, and its status.

## What does NOT go here

| It is... | It goes in |
|---|---|
| The strategy itself (what we make and why) | [`../Strategy/`](../Strategy/) |
| Something that runs by itself (a script, a scheduled job) | [`../Automations/`](../Automations/) |
| Channel raw material (transcripts, scripts, channel numbers) | [`../channels/<channel>/`](../channels/) |

## How to add a plan

1. Copy [`_template/`](_template/) to `<scope>/<YYYY-MM-DD>_<short-name>/`.
   - `<scope>` is the channel folder name (for example `nukeit`), or `general`.
2. Fill in its `README.md`. Always link the strategy it carries out, with a relative link into `../Strategy/`.
3. Add one row to the index below.
4. When a plan is finished or replaced, change its status. Don't delete it.

## Rules

- **Relative links only**, never `https://github.com/<owner>/...`, so the plans keep working if the repo is renamed or moves to a new owner.
- Every action has an owner (**YOU** or **DELEGATE: <role>**) and a "done when".
- House style from [`../CLAUDE.md`](../CLAUDE.md): short points, "we/our" voice, no em or en dashes, no emojis in page layouts.
- No secrets, no personal phone numbers or bank details, no media files.

## Keep it complete (every time we add something)

1. Copy `_template/` and fill every part of the new README. No blanks.
2. Add one row to the index below.
3. Add a dated entry to [`../docs/PROJECT_HISTORY.md`](../docs/PROJECT_HISTORY.md).
4. If it changes how we work, update [`../docs/claude_memory/`](../docs/claude_memory/) and the local memory copy.
5. Refresh the chat copy (`python tools/export_chat.py`), then commit and push.

## Index

| Date | Scope | Plan | Carries out strategy | Status | Folder |
|---|---|---|---|---|---|
| 2026-11-11 | general | Strategist role: Clause 4 duties, how often, and share of time | [`nukeit/2026-11-11_growth-strategy`](../Strategy/nukeit/2026-11-11_growth-strategy/) | Draft (until JD and KPIs arrive) | [`general/2026-11-11_strategist-role-time-split/`](general/2026-11-11_strategist-role-time-split/) |
| 2026-11-14 | nukeit | Six-month action points: Sree's actions by time, and delegated actions by person (Prabha, hosts, Claude, editors, designer, posting team) | [`nukeit/2026-11-11_growth-strategy`](../Strategy/nukeit/2026-11-11_growth-strategy/) | Running | [`nukeit/2026-11-14_six-month-action-points/`](nukeit/2026-11-14_six-month-action-points/) |
