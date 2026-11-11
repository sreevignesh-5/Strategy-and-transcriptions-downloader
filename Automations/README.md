# Automations

Content automations live here, and we run them from here. Nothing is built yet. It grows when we automate a content job.

**Planned for later (not built):** [`BACKLOG.md`](BACKLOG.md) lists 12 automations, the free stack, and the strict rules for the daily trend scan (pillar topics only, or "No topic for today"). Build one only when the user asks.

## What goes here

- Scripts and jobs that do content work by themselves, for example:
  - pulling channel numbers;
  - scanning trends;
  - downloading transcripts;
  - building reports;
  - checking an upload before it goes live;
  - sending alerts.
- One folder per automation: `Automations/<short-name>/`, holding its `README.md`, its script and its settings.

## What does NOT go here

| It is... | It goes in |
|---|---|
| A strategy (what we make and why) | [`../Strategy/`](../Strategy/) |
| A plan people carry out (calendars, checklists, roles) | [`../Operations/`](../Operations/) |
| The tools made before this folder existed (`youtube_captions`, `tanglish_whisper`, `transcribe_skill`) | They stay in [`../tools/`](../tools/), because the skills and guides point there |

## Rules that keep every automation working on any computer and for any repo owner

1. **Never type the owner name, the repo name or a computer's folder path.**
   - Use [`_shared/repo_context.py`](_shared/repo_context.py). At run time it gives the repo's root folder, owner, name, web address and main branch.
   - It reads them from GitHub Actions' own variables, or from `git remote get-url origin`.
   - If the repo is renamed, moved to a new owner or cloned somewhere else, nothing needs changing.
2. **All paths are relative to the repo root** (from `repo_root()`).
3. **Secrets (API tokens) only in environment variables or GitHub repository secrets.** Never in a file, never printed. When the repo moves to a new owner, re-add the secrets under the new repo's Settings if they did not move with it.
4. **GitHub only runs workflows from [`../.github/workflows/`](../.github/workflows/).** Keep each workflow file thin: it just runs `python Automations/<name>/run.py`.
   - Inside workflows use `${{ github.repository }}` and `${{ github.event.repository.default_branch }}`, never a typed owner or branch name.
5. **Safety first (house rules from [`../CLAUDE.md`](../CLAUDE.md)):**
   - every automation has a `--dry-run`;
   - paid services need the user's yes and a cost cap on every run;
   - stop at once on HTTP 429 or a bot check, and never loop retries;
   - no media files in the repo.
6. **Outputs go only where the automation's README says** (for example `channels/<channel>/data/`).

## How to add an automation

1. Copy [`_template/`](_template/) to `Automations/<short-name>/`.
2. Fill in its `README.md`: what it does, how it starts (by hand, on a schedule, or from a workflow), inputs, outputs, cost, how to run it and how to stop it.
3. Write the job in `run.py`. The template already finds the repo through `_shared/repo_context.py`.
4. Test with `--dry-run`, then add a row to the index below.

## Run

From anywhere inside the repo:

```
python Automations/<short-name>/run.py --dry-run
python Automations/<short-name>/run.py
```

Check what the automations will see:

```
python Automations/_shared/repo_context.py
```

## Keep it complete (every time we add something)

1. Copy `_template/` and fill every part of the new README. No blanks.
2. Add one row to the index below, and remove the idea from [`BACKLOG.md`](BACKLOG.md) once it is built.
3. Add a dated entry to [`../docs/PROJECT_HISTORY.md`](../docs/PROJECT_HISTORY.md).
4. If it changes how we work, update [`../docs/claude_memory/`](../docs/claude_memory/) and the local memory copy.
5. Refresh the chat copy (`python tools/export_chat.py`), then commit and push.

## Index

| Name | What it does | Starts by | Output | Status |
|---|---|---|---|---|
| | (nothing built yet; planned ones are in [`BACKLOG.md`](BACKLOG.md)) | | | |
