# Starter prompts (copy, paste, done)

Paste these into the Claude app's **Code** tab. Each one works on its own; you don't need to explain anything else.

---

## Prompt 1: Connect me to my GitHub work (use this first on any new computer or account)

```
Download my private GitHub repo https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader into this folder (git clone). If Git or sign-in is missing, guide me step by step like I'm a beginner.
Then read CLAUDE.md, docs/MASTER_GUIDE.md, docs/PROJECT_HISTORY.md and everything in docs/claude_memory/.
Copy the docs/claude_memory/ files into your own memory folder so you remember them in future chats.
Then tell me in 5 short lines: what this project is, what's done, and what's next. Ask me what I want to do.
```

## Prompt 2: Continue where we left off

```
Read CLAUDE.md and docs/PROJECT_HISTORY.md, run git pull, then tell me the open tasks in simple words and which one you suggest we do first.
```

## Prompt 3: Write a NukeIt reel script

```
Read nukeit/playbook/nukeit_scripting_playbook.md and the finished scripts in nukeit/scripts/reels/.
Write a reel script on: <TOPIC>.
NukeIt style, Tanglish, Prabha and Swetha, layers, crisp and info-packed, zigzag lines with gaps.
Check every number on the web with sources. Score it on the 24-point checklist. Then save it to nukeit/scripts/reels/ and push to GitHub.
```

## Prompt 4: New topic ideas

```
Read CLAUDE.md, docs/STATS.md, nukeit/briefs/ and the transcripts so you know what NukeIt already covered.
Give me 6 fresh <long-form / reel> topics in NukeIt style: topic, angle, why this, why now, why Tamil people will click, story flow, checked numbers with sources.
No repeats of old topics. Make it a NEW HTML page in nukeit/briefs/ and push to GitHub.
```

## Prompt 5: Make a PDF of my script

```
Here is my final script. Don't change anything. Make a clean PDF (headings only, no colour highlight, speaker name Prabha not Host), save it in nukeit/scripts/reels/ with a markdown copy, and push to GitHub:
<PASTE SCRIPT>
```

## Prompt 6: Transcribe new Tamil videos

```
Follow tools/README.md. Set up the tools if needed, then transcribe <CHANNEL URL or VIDEO LINKS> with our Tanglish Whisper pipeline.
Save the Tanglish transcripts in nukeit/transcripts/, push to GitHub, then run the cleanup script to free space (ask me before deleting the model cache).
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
Check that everything is pushed to GitHub, then tell me what big local folders and caches can be deleted and how much space each frees. Delete only after I say yes.
```

## Prompt 10: I'm confused

```
Read docs/MASTER_GUIDE.md and explain in very simple words: what this repo is, what each folder is for, and what I should do next.
```
