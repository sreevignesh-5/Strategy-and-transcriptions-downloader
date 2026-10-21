# MASTER GUIDE: start here

This guide assumes you know nothing about GitHub or coding. Follow it step by step and you will be fine.

---

## Part 0. The 30-second picture

- **What is this?** A "repo" (repository) is a folder that lives on GitHub's website. This one holds all our NukeIt and Think School work.
- **Why is it on GitHub?**
  1. **To free up space on the laptop.** The local folders can be deleted once they are here.
  2. **To work from anywhere.** Any computer or any Claude account can pick up exactly where we stopped.
  3. **To keep a safe backup** with full history. Every saved change can be brought back.
- **Who can see it?** Only you. It is a **private** repo, so only people you invite can open it.
- **Where is it?** https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader

---

## Part 1. The fastest way: let Claude do everything

You do not need to learn Git. Claude Code can do all of it for you.

### Step 1: Install the two things you need (one time per computer)

1. **Claude desktop app.** Download it from https://claude.ai/download and sign in. We use its **Code** tab.
2. **Git.** This is the tool that talks to GitHub.
   - **Windows:** go to https://git-scm.com/download/win, download it, then click Next on every screen (the defaults are fine).
   - **Mac:** open the Terminal app, type `git --version` and press Enter. If a box asks to install, click Install.

### Step 2: Make sure you can sign in to GitHub

- The repo is private, so the computer needs your GitHub login.
- The first time Claude downloads the repo, a **GitHub sign-in window** pops up. Click **"Sign in with your browser"**, then **Authorize**.
- If you are using **a different GitHub account** (or a teammate is), the repo owner must invite them first:
  1. On GitHub, open the repo.
  2. Go to **Settings**, then **Collaborators**, then **Add people**.
  3. Enter their GitHub username.

  They then accept the invite in their email.

### Step 3: Open a folder in Claude Code and paste the starter prompt

1. Open the Claude app, go to the **Code** tab, and pick or create an empty folder (for example `Documents\NukeIt`).
2. Paste **Prompt 1** from [`STARTER_PROMPTS.md`](STARTER_PROMPTS.md): "Connect me to my GitHub work".
3. Claude will:
   - download the repo;
   - read `CLAUDE.md` and the memory notes;
   - tell you what is there;
   - ask what you want to do next.

That's it. From now on, ask in plain words. For example: "write a reel script on topic 3", or "save my changes to GitHub".

---

## Part 2. What is where (the map)

```
Nuke-strategy-and-transcriptions-downloader/
├── README.md              short front page
├── CLAUDE.md              rules Claude reads automatically (how to behave)
├── docs/
│   ├── MASTER_GUIDE.md    this file
│   ├── STARTER_PROMPTS.md copy-paste prompts
│   ├── PROJECT_HISTORY.md what each chat did, decisions, what's next
│   ├── STATS.md           key numbers (channel, videos, reels, Shorts)
│   ├── DATA_INVENTORY.md  every file and what it is
│   └── claude_memory/     Claude's memory notes from the original chats
├── nukeit/
│   ├── briefs/            long-form brief + reels brief (HTML pages)
│   ├── playbook/          how NukeIt writes scripts (read before writing any script)
│   ├── scripts/reels/     finished reel scripts
│   ├── transcripts/       13 long-form videos + 68 reels, in Tanglish
│   ├── data/              views, likes, comments for all videos/reels/Shorts
│   ├── research/          fact-check notes behind the reels topics
│   └── source_files/      original PDFs and HTML we were given
├── thinkschool/           Think School: 199 transcripts + analysis
├── tools/
│   ├── youtube_captions/  YouTube caption downloader (any channel)
│   ├── tanglish_whisper/  accurate Tamil speech-to-text pipeline
│   ├── setup_*.ps1/.sh    installs everything the tools need
│   └── cleanup_*.ps1/.sh  deletes the big stuff when you are done
└── archive/               the full old chat (zip + readable copy)
```

**How to open a file without Claude:** on the GitHub website, click into the folder, then click the file. Markdown (`.md`) files show nicely formatted. For a `.html` brief or a PDF, click the file, then the **download** button (the down-arrow icon), then double-click the downloaded file.

---

## Part 3. What each chat was for (so you don't get confused)

| Chat / phase | Goal | Result (where it is now) |
|---|---|---|
| **1. Think School transcripts** | Download transcripts of Think School's 200 latest solo case studies (10-40 min, no podcasts) safely | 199 transcripts: `thinkschool/ThinkSchool_Transcripts_199.md` |
| **2. Think School analysis** | Find the research and storytelling patterns behind Think School case studies | `thinkschool/ThinkSchool_Analysis_and_Findings.md`, `findings.md`, `analysis_notes/` |
| **3. Claude Project files** | Squeeze the transcripts and findings into 1-2 files for a Claude Project | `thinkschool/extra_versions/` |
| **4. Runbook for a senior** | A file that lets anyone re-run the caption download from Claude Code without failing | `tools/youtube_captions/YouTube_Transcript_Runbook.md` |
| **5. NukeIt long-form transcripts** | Accurate Tanglish transcripts of NukeIt's long videos (YouTube has no Tamil captions, so we built a Whisper pipeline) | All 12 talking videos covered (7 from our pipeline + 6 from Gemini, with 1 overlap): `nukeit/transcripts/` (see its README) |
| **6. Long-form topic brief** | 6 new long-form topics the founder will love, in NukeIt style, fact-checked | `nukeit/briefs/nukeit_topic_brief.html` |
| **7. Reels topic brief** | Study all 68 reels, then 6 fresh short-form topics | `nukeit/briefs/nukeit_reels_brief.html` |
| **8. Scripting decode** | Line-by-line decode of how NukeIt writes: hook, curiosity, payoff, CTA | `nukeit/playbook/nukeit_scripting_playbook.md` |
| **9. Reel scripts** | Reel 1 (Anirudh/Hukum) final; Reel 2 (Zoho) draft | `nukeit/scripts/reels/` |
| **10. GitHub push** | Save everything here, free laptop space, make it usable from any account | This repo |

The full story with dates and decisions is in [`PROJECT_HISTORY.md`](PROJECT_HISTORY.md).

---

## Part 4. Rules for Claude (also in CLAUDE.md)

**Claude SHOULD:**
- Read `CLAUDE.md`, `docs/claude_memory/` and the playbook before doing NukeIt work.
- Write briefs in "we/our" voice, short and point-wise, in easy English.
- Check every number on the web, with a source link and a date.
- Write scripts in Tanglish, one punchy line per row, with Prabha and Swetha as speakers.
- Save work to GitHub after every meaningful change, and say so in one line.
- When you rewrite text, keep your version. Claude fixes only spelling and facts, and says exactly what it changed.

**Claude should NOT:**
- Use em dashes or en dashes, or emojis or icons in page layouts.
- Invent numbers or present rumours as facts.
- Repeat topics NukeIt already covered (check `docs/STATS.md` and the transcripts).
- Reproduce song lyrics.
- Push passwords, API tokens, audio, or the big environments to GitHub.
- Delete anything on the laptop without asking you first.
- Use free proxy lists or browser cookies to get around YouTube blocks.

---

## Part 5. Using the tools again (transcribing new videos)

You only need this if you want **new** transcripts. Just ask Claude, for example: "Transcribe NukeIt's 3 newest long videos using our Tanglish pipeline". Claude will follow `tools/README.md`. Here is what happens behind the scenes.

### Which tool to use?

| You want | Use | Needs |
|---|---|---|
| Transcripts of an **English or Hindi** YouTube channel that has captions (like Think School) | `tools/youtube_captions/yt_transcripts.py` | Python. Optional Apify account (cloud, a few cents per 200 videos) if YouTube blocks your internet |
| Accurate transcripts of **Tamil/Tanglish** videos with no captions (like NukeIt) | `tools/tanglish_whisper/` | Python, ffmpeg, about 12 GB of free disk, and ideally an NVIDIA graphics card |

### What gets downloaded, and where (important for storage)

| Thing | Size | Where it goes | Is it on GitHub? |
|---|---|---|---|
| `.venv` (Whisper, yt-dlp, etc.) | about 2.4 GB | inside the repo folder on your computer | No (rebuilt by setup) |
| `.venv-demucs` (music remover) | about 4.4 GB | inside the repo folder on your computer | No (rebuilt by setup) |
| Whisper large-v3 model + Demucs model | about 4.4 GB | `C:\Users\<you>\.cache\huggingface` (Mac: `~/.cache/huggingface`) | No (downloads by itself on first run) |
| Video audio files | about 7 MB per video | `audio/` and `vocals/` inside the repo folder | No |
| **Transcripts (the result)** | small | `nukeit/transcripts/` | **Yes**, save these to GitHub |

Everything big lives **on your computer only**, and only while you are transcribing. GitHub stores just the small text results.

### Steps (Claude runs these for you)

1. **Setup** (one time): run `tools\setup_windows.ps1` on Windows or `bash tools/setup_mac_linux.sh` on Mac/Linux.
2. **Transcribe:** follow `tools/README.md`. In short: list the videos, download the audio, remove the music, transcribe with Whisper, convert to Tanglish, then save to GitHub.
3. **Clean up** (frees about 12 GB): run `tools\cleanup_windows.ps1` or `bash tools/cleanup_mac_linux.sh`.

---

## Part 6. How to clear space and caches safely

Do these **only after** Claude confirms "everything is saved to GitHub".

1. **Inside the repo folder:** run the cleanup script (Part 5, step 3). It deletes `.venv`, `.venv-demucs`, `audio/`, `vocals/` and `__pycache__`.
2. **Model cache:** the cleanup script asks before deleting `~/.cache/huggingface` (about 4.4 GB).
3. **The whole local folder:** if you don't plan to work on this computer for a while, delete the whole repo folder. GitHub keeps everything. You can download it again with Prompt 1.
4. **Claude's chat history:** old chats live in `C:\Users\<you>\.claude\projects\`. The full chat is already saved in `archive/`, so you can remove old project folders there if you need space. Ask Claude first: "Which Claude project folders can I safely delete?"

---

## Part 7. Day-to-day: saving and getting the latest

Say these to Claude in plain words:

| You say | Claude does |
|---|---|
| "Save my work to GitHub" | `git add`, `git commit`, `git push` |
| "Get the latest from GitHub" | `git pull` |
| "What changed since last time?" | shows `git log` in simple words |
| "Undo my last change" | safely reverts it; nothing is lost |
| "Show me the files" | lists the repo map |

---

## Part 8. Using claude.ai chat or a Claude Project (no Claude Code)

1. Create a Claude Project and name it "NukeIt".
2. Paste the content of `CLAUDE.md` into the project's **instructions**.
3. Upload these files from GitHub (download each, then upload):
   - `nukeit/playbook/nukeit_scripting_playbook.md` (most important);
   - `docs/claude_memory/nukeit-deliverable-preferences.md`;
   - `docs/STATS.md`;
   - `nukeit/transcripts/reels_68_tanglish.txt`;
   - the long-form transcripts you need (in `nukeit/transcripts/longform_tanglish/`);
   - the scripts in `nukeit/scripts/reels/`, as examples of the voice.
4. For Think School work, upload `thinkschool/extra_versions/ThinkSchool_199_CLAUDE_40K.md` and `thinkschool/findings.md`.

---

## Part 9. Troubleshooting

| Problem | Fix |
|---|---|
| "Repository not found" when downloading | You're signed in to the wrong GitHub account, or you weren't invited. See Part 1, Step 2. |
| Git asks for a password | GitHub no longer accepts passwords here. Use the browser sign-in pop-up, or ask Claude to set up sign-in for you. |
| "git is not recognized" | Git isn't installed. See Part 1, Step 1, then restart the Claude app. |
| YouTube says "IpBlocked" or "429 Too Many Requests" | YouTube blocked your internet for a while. Stop. Wait a few hours, use another network, or use Apify (cloud). **Never** use free proxies or browser cookies. |
| Whisper is very slow | There's no NVIDIA GPU, so it runs on the CPU (about 10x slower). It still works. Run it overnight or use fewer videos. |
| "CUDA" or "cudnn" errors | Run the setup script again. It installs the GPU libraries inside `.venv`. |
| The `.html` brief shows as code on GitHub | Download it and double-click it, so it opens in your browser. |
| A push fails with "file too large" | A media file slipped in. Ask Claude: "remove the large file from the commit". |

---

## Part 10. What's next (open tasks)

1. **Reel 2 (Zoho):** this is a draft. Read it, edit it, then ask Claude to make the PDF (same style as Reel 1, with Prabha as speaker and no colour highlight).
2. **Reels 3-6:** write scripts for the remaining reels-brief topics (jewellery "wastage" line, Tirupati hair, pink tax, wedding cost vs education). Use the playbook and score each script on its 24-point checklist (20 or more to shoot).
3. **Long-form scripts:** expand any of the 6 long-form picks (Sun TV, CSK, Campa, Diwali discount, MRF, Hatsun) into full scripts.
4. **Re-check fast-moving facts before shooting:** for example, the Anirudh and Kaviya Maran reception (21 Nov 2026) and any auction or fee dates.
5. **Missing items worth redoing if needed:**
   - The transcript of Instagram reel `DeLw2M6mx8n` (made in the first chat) was lost and never redone.
   - The brand-quiz video `Y2C-jaKBiFU` has no transcript (it's a game format).
6. **Keep this repo updated:** after each new brief or script, say "save to GitHub".
