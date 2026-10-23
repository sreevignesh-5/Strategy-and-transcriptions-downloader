# Starter prompts (copy, paste, done)

Paste these into the Claude app's **Code** tab. Each one works on its own; you don't need to explain anything else.

- **Prompt 1** goes into a new, **empty** folder (the first time on a computer).
- **All the others** go into the repo folder (the one that contains `CLAUDE.md`). Always open that same folder.

---

## Prompt 1: Connect me to my GitHub work (use this first on any new computer or account)

```
Download my private GitHub repo straight into this folder by running exactly:
git clone -c core.longpaths=true https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader .
(The dot at the end matters: it makes this folder the repo, so CLAUDE.md loads by itself next time. core.longpaths lets Windows handle the long file names.)
If git says the folder is not empty, do NOT clone into a subfolder. Instead run: git init; git remote add origin https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader; git config core.longpaths true; git fetch origin; git checkout -t origin/main
If Git or GitHub sign-in is missing, guide me step by step like I'm a beginner. If no sign-in window appears (for example on a Mac), tell me to install GitHub CLI and run "gh auth login --web" and then "gh auth setup-git" in a Terminal I open myself.
Run "git config user.name". If it is empty, ask me once which name and email to use, then set them for this repo only.
Then read CLAUDE.md, docs/MASTER_GUIDE.md, docs/PROJECT_HISTORY.md and everything in docs/claude_memory/.
Copy the docs/claude_memory/ files into your own memory folder so you remember them in future chats.
Then tell me in 5 short lines: what this project is, what's done, and what's next. Ask me what I want to do.
```

## Prompt 2: Continue where we left off (use this every time after Prompt 1)

```
Read CLAUDE.md, docs/PROJECT_HISTORY.md and docs/MASTER_GUIDE.md Part 10, run git pull, then tell me the open tasks in simple words and which one you suggest we do first.
```

## Prompt 3: Write a NukeIt reel script

```
Read channels/nukeit/playbook/nukeit_scripting_playbook.md and the finished scripts in channels/nukeit/scripts/reels/.
Write a reel script on: <TOPIC>.
NukeIt style, Tanglish, Prabha and Swetha, layers, crisp and info-packed, zigzag lines with gaps.
Check every number on the web with sources. Score it on the 24-point checklist. Then save it to channels/nukeit/scripts/reels/ and push to GitHub.
```

## Prompt 4a: New long-form topic ideas

```
Read CLAUDE.md, docs/STATS.md, channels/nukeit/briefs/ and the transcripts so you know what NukeIt already covered.
Give me 6 fresh long-form topics in NukeIt style. Use exactly the card format of channels/nukeit/briefs/nukeit_topic_brief.html:
- Top line: how many are tied to this month's news (NOW) and how many are TIMELESS, and the date every number was checked. Tag each pick NOW or TIMELESS, with its posting window.
- Each card, in this order: 2 titles from NukeIt's own title templates; Why this topic (first line "Strategy: ..."); Why now; Why Tamil people will click; The angle; Opening (Tanglish, zigzag, ends with "Let's Nuke It!"); Money map (4-6 plain boxes showing cause and effect, no icons); Video flow (7-8 steps linked by "But" and "So"); Numbers (checked, each with a source link); Careful (one line, "we should...").
- End with an "Also checked (backups)" section.
Zigzag means: join two short sentences into one long line, then a short punch line, and keep alternating.
Also read channels/nukeit/playbook/topic_selection_method.md, channels/nukeit/research/longform_topic_backlog.md and the DO NOT SAY list in channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md.
No repeats unless there is a clearly new angle. Make it a NEW HTML page in channels/nukeit/briefs/. Check how it looks at desktop and phone width before publishing. Then push to GitHub.
```

## Prompt 4b: New reel topic ideas

```
Read CLAUDE.md, docs/STATS.md, channels/nukeit/briefs/ and the transcripts so you know what NukeIt already covered.
Give me 6 fresh reel topics in NukeIt style. Use exactly the format of channels/nukeit/briefs/nukeit_reels_brief.html:
topic, angle, why this, why now, story flow, checked numbers with sources, and one careful line. No money map, no titles needed. Keep it to 2-3 pages.
Also read channels/nukeit/playbook/topic_selection_method.md and channels/nukeit/research/longform_topic_backlog.md.
No repeats unless there is a clearly new angle. Make it a NEW HTML page in channels/nukeit/briefs/ and push to GitHub.
```

## Prompt 5: Make a PDF of my script

```
Here is my final script. Don't change anything.
Make a clean PDF with our script PDF maker, in the same style as Reel 1 (headings only, no colour highlight, speaker name Prabha not Host):
python tools/make_script_pdf.py <in.md> <out.pdf> --title "Reel N: <title>" --subtitle "NukeIt · Prabha & Swetha skit"
(Use the .venv Python: .venv/Scripts/python on Windows, .venv/bin/python on Mac. If .venv is missing, a small one is enough for the PDF: py -3.14 -m venv .venv (Mac: python3.14 -m venv .venv), then .venv/Scripts/python -m pip install reportlab (Mac: .venv/bin/python). The full setup can reuse this .venv later.)
Save the PDF and a markdown copy in channels/nukeit/scripts/reels/, and push to GitHub:
<PASTE SCRIPT>
```

## Prompt 6: Transcribe new Tamil videos

```
Follow tools/README.md. Set up the tools if needed, then transcribe <CHANNEL URL or VIDEO LINKS> with our Tanglish Whisper pipeline.
Save the Tanglish transcripts in channels/nukeit/transcripts/, push to GitHub, then run the cleanup script to free space.
Never delete audio, vocals or the MP3s. Ask me before deleting the models (-DeleteModels, Mac: --delete-models) or any audio (-DeleteAudio, Mac: --delete-audio).
```

## Prompt 7: Download captions for a YouTube channel (English/Hindi)

```
Use tools/youtube_captions/yt_transcripts.py (see its runbook) to download transcripts of the latest <N> videos from <CHANNEL URL>, <MIN>-<MAX> minutes, no podcasts. Stop if YouTube blocks us; never use proxies or cookies. Save the result and push to GitHub.
```

## Prompt 8: Save my work

```
Save everything to GitHub with a clear message, and confirm in one line.
```

## Prompt 9: Free up space

```
Check that everything is pushed to GitHub, then tell me what big local folders and caches can be deleted and how much space each frees. Follow docs/MASTER_GUIDE.md Part 6.
Never delete audio, vocals or the MP3s, or any other audio or video file. Never delete whole folders like Downloads or Desktop.
Ask me before deleting the models. Show me the exact list first, and delete only after I say yes.
```

## Prompt 10: I'm confused

```
Read docs/MASTER_GUIDE.md and explain in very simple words: what this repo is, what each folder is for, and what I should do next.
```

## Prompt 11: Ask my Think School files

```
Read channels/thinkschool/ThinkSchool_Analysis_and_Findings.md. Answer: <QUESTION>.
If you need exact words, look up the video by its number in channels/thinkschool/ThinkSchool_Transcripts_199.md. Don't do new research.
```

## Prompt 12: Research a topic Think School style

```
Read channels/thinkschool/findings.md section 1.9. Build the 13-step research brief for <TOPIC>.
Check every number on the web with a source link and date.
```
