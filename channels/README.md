# Channels

One folder per channel. All strategy, research, scripts and data for a channel live in its folder.

| Folder | Channel | What's inside |
|---|---|---|
| `nukeit/` | NukeIt (YouTube @NukeIt_Official, Instagram @nuke.it._) | Briefs, scripting playbook, reel scripts, transcripts, stats, research |
| `thinkschool/` | Think School (YouTube @ThinkSchool) | 199 transcripts, analysis of how they build case studies, research engine |
| `epaphraa/` | Epaphra (YouTube @epaphraa) | 41 case-study videos transcribed (Tanglish v2), strategy decode, forensics, mission page; skills `epaphra-research` and `epaphra-script` |
| `kallaway/` | Kallaway Marketing (YouTube @kallawaymarketing, English) | 103 long-form transcripts (captions), decode, skills `kallaway-research` and `kallaway-script` (writes in Tanglish) |
| `_template/` | (starter) | Empty structure to copy for a new channel |

## Adding a new channel

Say to Claude: **"New channel: <name>, <link>. Get the transcripts and build its research and script skills."** Claude follows `docs/NEW_CHANNEL_PIPELINE.md` end to end (transcripts, decode, skills, tests, zip). For a folder only, say **"Add a new channel: <name>, <YouTube/Instagram links>."** Claude will:
1. Copy `_template/` to `channels/<channel-name>/` (lowercase, no spaces, e.g. `channels/finance-boosan/`).
2. Fill `README.md` in the new folder (who, links, goal) and add a row to the table above.
3. Put every file for that channel only inside its folder, using the same subfolders.
4. Use the shared tools in `tools/` (they work for any channel).
5. Save to GitHub.
