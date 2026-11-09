# Requirements check: everything the user asked for (4 to 9 Nov 2026)

Read back from the whole chat on 9 Nov 2026. Each line: the request, where it lives, and how it was checked.

| # | The user asked for | Where it is | Checked how |
|---|---|---|---|
| 1 | Master research and script skills for Think School, NukeIt and Epaphra, plus the strategist brain | `.claude/skills/` (7 skills) | frontmatter and paths audit; all load |
| 2 | Research 60 to 120 minutes, multi-layer, original sources, no fake information, better than the channel | each research SKILL.md (HARD RULES, L0 to L7), `research_guard.py` | mock runs: early finish refused |
| 3 | Research hands over an HTML or PDF with every detail, story and touch point for the script | `make_brief.py`, `brief_schema.md`, `references/examples/` | 3 briefs built as HTML and PDF, checked at 1280 and 390 px |
| 4 | The script skill writes like the channel or better, including stories told so viewers stay to the end | `storytelling_craft.md`, `script_patterns.md`, checklists | 6 test scripts pass `check_script.py` |
| 5 | Every structure the channel uses (chapter-wise, whole story, non-linear...), each with detailed writing instructions | `script_patterns.md`: NukeIt 13 reel + 10 long-form, Epaphra 13, Think School 13 | every video labelled (`pattern_labels.json`) |
| 6 | Everything from the transcripts inside the skills; works without transcripts or the repo | per-video banks, snapshots, examples, `from_script_skill/` | run from a copy outside the repo and from inside the zip |
| 7 | The brain inside every skill | `references/brain/` in all 6 channel skills | `build_snapshots.py` |
| 8 | The process done 5 times (transcripts, decode, build, check), fixing mistakes each round | `docs/skill_build_log/master_v2/R1` to `R5` logs | logs list every fix |
| 9 | One zip of all skills, in GitHub and in chat, same name each time | `deliverables/channel_skills_master_2026-11-05.zip` | rebuilt and sent after every change |
| 10 | One agent only; never shorten a step to save tokens | CLAUDE.md section 3; brain "One agent" section | followed in this build |
| 11 | Hard 60 to 120 minute clock by research type and category | HARD RULES table; `research_guard.py` | minimum by type and category tested (60, 90, 120) |
| 12 | Each fact checked 3 to 5 times; search more when wrong; eliminate what stays unclear | HARD RULES 2 to 4; `make_brief.py` and `check_script.py` gates | mock: eliminated fact blocks the brief and the script |
| 13 | After a refusal, real work at once, never sit idle and come back | HARD RULE 6; worked-minutes clock; DO NOW list | idle run (100 min wall, 6 worked) refused; notes-only run refused |
| 14 | Use in Claude Code; on a new computer, give the repo link and say "set up this" and everything works the same | STARTER_PROMPTS Prompt 1 (clone, memory, Python, PDF extras, skill check); CLAUDE.md loads by itself | Windows output fix: the tools no longer crash on the rupee sign |
| 15 | Do not touch the Transcription-downloader repo | read-only rule in `NEW_CHANNEL_PIPELINE.md` | no commits or local changes there |
| 16 | Future channels: transcripts to skills from one prompt, full rules, a dynamic repo | `docs/NEW_CHANNEL_PIPELINE.md`, `tools/new_channel_skills.py`, `channels/skills_registry.json`, `tools/skill_kit/`, STARTER_PROMPTS Prompt 15 | the new-channel starter tested in a scratch copy |

## Honest limits (not things a file can fix)
- Research quality depends on web access on the computer that runs it. On a normal PC, Claude Code can open web pages, which is better than this cloud session.
- The clock counts logged work. The rules forbid fake logging, but the quality of each check still rests on the model doing it honestly; the checks are visible in `claims.jsonl` for review.
- The 6 test scripts are drafts that prove the skills, not approved scripts. The 3 sample briefs predate the hard rules (marked legacy).
