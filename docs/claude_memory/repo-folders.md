---
name: repo-folders
description: Top-level folders by kind of work (Strategy/, Operations/, Automations/) and the rule that the repo must work under any owner or name
metadata:
  type: feedback
---
Since 11 Nov 2026 the repo has three top-level folders for work, each with a README (rules + index) and a `_template/`:
- `Strategy/`: ALL strategy work. When strategy work is done, only this folder grows. New work goes in `Strategy/<scope>/<YYYY-MM-DD>_<short-name>/` (scope = channel folder name or `general`), with one row added to the index in `Strategy/README.md`. Don't rewrite old strategies; make a new dated folder and mark the old one "Replaced by". First entry: `Strategy/nukeit/2026-11-11_growth-strategy/`.
- `Operations/`: execution and operational plans that carry out a strategy (calendars, checklists, SOPs, roles, trackers). Each plan links the strategy it carries out. Empty until needed.
- `Automations/`: content automations, run from there (`python Automations/<name>/run.py --dry-run`). Scripts find the repo with `Automations/_shared/repo_context.py`. GitHub workflows stay in `.github/workflows/` but only call these scripts. Empty until needed.
- Channel raw material (transcripts, briefs, scripts, numbers) stays in `channels/<channel>/`. Older strategy decodes stay where the skills read them (listed in `Strategy/README.md`).

**Owner-proof rule:** everything must keep working if the repo is renamed, moved to a new owner or cloned elsewhere. So:
- relative links in docs;
- no typed owner or repo names, and no computer paths, in code or workflows (`repo_context.py` in scripts, `${{ github.repository }}` in workflows);
- find the remote with `git remote get-url origin`.

**Keep-complete rule (user, 11 Nov 2026):** every new item in Strategy/, Operations/ or Automations/ must be complete:
1. a filled README from `_template/` (no blanks);
2. a row in that folder's index;
3. a dated PROJECT_HISTORY entry;
4. updated memory notes (here and local) if it changes how we work;
5. a refreshed chat copy, then commit and push.

The checklist is in the root README and in each folder's README ("Keep it complete").

**Why:** the user wants strategy, execution and automation kept apart, so each grows on its own, and wants the repo to survive an ownership change (request of 11 Nov 2026).
**How to apply:** before saving any new file, decide which of the three folders (or `channels/`) it belongs to, and update that folder's index. Related: [[nukeit-github-repo]].
