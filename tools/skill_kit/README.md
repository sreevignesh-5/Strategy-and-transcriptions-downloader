# Skill kit: the channel-neutral tools inside every channel skill

These files are the master copies. `docs/skill_build_log/master_v2/build_snapshots.py` copies them into every channel skill listed in `channels/skills_registry.json`, so a fix made here reaches all channels at once. Edit them here, never only inside one skill.

| File | Goes into | What it does |
|---|---|---|
| `research_guard.py` | `<ch>-research/scripts/` | The hard research rules: 60 to 120 minute clock by type and category (worked minutes only), 3 to 5 logged checks per claim, resolve, eliminate, a DO NOW list after every HOLD |
| `make_brief.py` | `<ch>-research/scripts/` | `brief.json` + `claims.jsonl` to `brief.html` (and PDF), with the readiness check |
| `brief_schema.md` | `<ch>-research/references/` | The brief's fields and quality rules |
| `check_script.py` | `<ch>-script/scripts/` | The draft gate: length per beat at the channel's measured speed (from the skill's `references/channel_profile.json`), timestamps, claim ids, hard-rule checks, DO NOT SAY, superlatives, dashes |

A new channel gets them with `python3 tools/new_channel_skills.py ...` (see `docs/NEW_CHANNEL_PIPELINE.md`).
