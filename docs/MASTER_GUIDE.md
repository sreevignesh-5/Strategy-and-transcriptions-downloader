# MASTER GUIDE: start here

This guide assumes you know nothing about GitHub or coding. Follow it step by step and you will be fine.

---

## Part 0. The 30-second picture

- **What is this?** A "repo" (repository) is a folder that lives on GitHub's website. This one holds all our NukeIt and Think School work.
- **Why is it on GitHub?**
  1. **To free up space on the laptop.** Most local folders can be deleted once they are here. Your audio and vocals stay on the laptop (your decision, 21 Oct 2026). See Part 6.
  2. **To work from anywhere.** Any computer or any Claude account can pick up exactly where we stopped.
  3. **To keep a safe backup** with full history. Every saved change can be brought back.
- **Who can see it?** Only you. It is a **private** repo, so only people you invite can open it.
- **Where is it?** On 11 Nov 2026: https://github.com/sreevignesh5/Strategy-and-transcriptions-downloader. If it is ever renamed or moved to a new owner, GitHub redirects this old address, and Claude can show the current one with `git remote get-url origin`. Nothing inside the repo depends on the address.

---

## Part 1. The fastest way: let Claude do everything

You do not need to learn Git. Claude Code can do all of it for you.

### Step 1: Install the two things you need (one time per computer)

Install them **in this order**:

1. **Git first.** This is the tool that talks to GitHub.
   - **Windows:** go to https://git-scm.com/download/win, download it, then click Next on every screen (the defaults are fine).
   - **Mac:** open the Terminal app, type `git --version` and press Enter. If a box asks to install, click Install.
2. **Then the Claude desktop app.** Download it from https://claude.ai/download and sign in. We use its **Code** tab.
   - The Code tab needs a **paid Claude plan** (for example Pro, Max, Team or Enterprise). On a free plan you will not see it.
   - If you installed Git **after** the app, fully quit the app and open it again, so it can find Git.

### Step 2: Make sure you can sign in to GitHub

The repo is private, so the computer needs your GitHub login.

- **Windows (usual case):** the first time Claude downloads the repo, a **GitHub sign-in window** pops up. Click **"Sign in with your browser"**, then **Authorize**.
- **Mac, or if no sign-in window appears:** set up the sign-in yourself, once, with GitHub's own tool (GitHub CLI). Claude cannot type into a sign-in screen for you.
  1. Install GitHub CLI:
     - Windows: open PowerShell, type `winget install GitHub.cli` and press Enter.
     - Mac: download the installer from https://cli.github.com and double-click it. (If you already have Homebrew, `brew install gh` also works.)
  2. Open a Terminal yourself (Mac: the Terminal app; Windows: PowerShell).
  3. Type `gh auth login --web` and press Enter. If it asks questions, choose **GitHub.com**, then **HTTPS**, then **Yes**.
  4. It shows a short code. Copy it, press Enter, paste the code into the browser page that opens, then click **Authorize**.
  5. Type `gh auth setup-git` and press Enter. Now Git uses this login.
- **Using a different GitHub account** (or a teammate is)? The repo owner must invite them first:
  1. On GitHub, open the repo.
  2. Go to **Settings**, then **Collaborators**, then **Add people**.
  3. Enter their GitHub username.

  They then accept the invite in their email.

### Step 3: Your name on saves (Claude does this for you)

- Git puts a name and email on every save. A new computer has none, so the first save fails with "Author identity unknown".
- Claude checks this once (`git config user.name`). If it is empty, Claude asks you which name and email to use (earlier saves used the name "Sree Vignesh"), then sets them for this repo only.

### Step 4: Open a folder in Claude Code and paste the starter prompt

1. Create a new, **empty** folder (for example `Documents\NukeIt`).
2. Open the Claude app, go to the **Code** tab and choose that folder.
3. Make sure the session runs **on this computer (Local)**, not in the cloud. The tools need your computer.
4. Paste **Prompt 1** from [`STARTER_PROMPTS.md`](STARTER_PROMPTS.md): "Connect me to my GitHub work".
   - It downloads the repo with `git clone <url> .` (note the dot at the end).
   - The dot puts the repo straight into this folder. Then Claude reads `CLAUDE.md` by itself every time you open the folder.
5. Claude shows **"Allow?"** boxes before it runs commands such as `git clone`. Read each one, then click **Allow** for the steps you asked for.
6. Claude will:
   - download the repo;
   - read `CLAUDE.md` and the memory notes;
   - tell you what is there;
   - ask what you want to do next.

**Next time:** always open **this same folder** in the Code tab, then paste Prompt 2.

That's it. From now on, ask in plain words. For example: "write a reel script on topic 3", or "save my changes to GitHub".

---

## Part 2. What is where (the map)

```
Strategy-and-transcriptions-downloader/
├── README.md              short front page
├── CLAUDE.md              rules Claude reads automatically (how to behave)
├── Strategy/              ALL strategy work: one dated folder per strategy + an index (README.md)
│   ├── _template/         copy this for a new strategy
│   └── nukeit/2026-11-11_growth-strategy/  growth plan + competitor map (HTML), research, data, sources
├── Operations/            execution and operational plans (README + _template)
│   ├── general/2026-11-11_strategist-role-time-split/  your duties: how often + share of time
│   └── nukeit/2026-11-14_six-month-action-points/      your action points + the team's (HTML pages for Prabha)
├── Automations/           content automations, run from here (nothing built yet)
│   ├── BACKLOG.md         12 planned automations, the free stack, trend-scan rules
│   ├── _template/         copy this for a new automation (README + run.py)
│   └── _shared/repo_context.py  finds the repo's folder, owner and name at run time
├── docs/
│   ├── MASTER_GUIDE.md    this file
│   ├── STARTER_PROMPTS.md copy-paste prompts
│   ├── PROJECT_HISTORY.md what each chat did, decisions, what's next
│   ├── STATS.md           key numbers (channel, videos, reels, Shorts)
│   ├── DATA_INVENTORY.md  every file and what it is
│   └── claude_memory/     Claude's memory notes (copied into a new account by Prompt 1)
├── deliverables/          channel_skills_master_2026-11-05.zip: all 7 skills in one download (with install README)
├── docs/NEW_CHANNEL_PIPELINE.md   new channel: transcripts to finished skills (one prompt: STARTER_PROMPTS Prompt 15)
├── channels/skills_registry.json  every channel and its skills (the build tools read it)
├── .claude/skills/nukeit-topic-finder/  topic finder skill: ranked topics page, prediction log, retrain (research: Strategy/nukeit/2026-11-14_topic-finder-research/)
├── tools/new_channel_skills.py    starts a new channel's skills; tools/skill_kit/ holds the shared skill tools
├── channels/              one folder per channel (transcripts, briefs, scripts, data, decodes)
│   ├── nukeit/
│   │   ├── briefs/            long-form brief + reels brief (HTML pages)
│   │   │   └── archive/       older brief versions (long-form v1)
│   │   ├── playbook/          how NukeIt writes scripts (read before writing any script)
│   │   ├── scripts/reels/     reel scripts (Reel 1 final + PDF, Reel 2 draft)
│   │   ├── transcripts/       12 long-form videos (the quiz has none) + 68 reels, in Tanglish
│   │   ├── data/              views, likes, comments for all videos/reels/Shorts
│   │   ├── research/          fact-check logs for reels AND long-form (DO NOT SAY list), backlog, reels decode
│   │   │   ├── source_documents/  original sources (PVR Inox, pink tax, Tirupati hair,
│   │   │   │                      TN electricity tariff, TNAU vegetable prices, UPI MDR, CSK/IPL, Campa/Kali)
│   │   │   └── analysis_scripts/  small scripts that worked out the numbers
│   │   └── source_files/      original PDFs and HTML we were given
│   ├── thinkschool/       Think School: 199 transcripts + analysis
│   │   ├── research_engine/   your "Case Study Machine" page (research blueprint)
│   │   └── extra_versions/    older and compressed copies (see Part 8)
│   └── _template/         empty starter: copied to channels/<new-channel>/ for each new channel
├── other/                 one-off items (Instagram reel DeLw2M6mx8n transcript)
├── tools/
│   ├── youtube_captions/  YouTube caption downloader (any channel)
│   ├── tanglish_whisper/  accurate Tamil speech-to-text pipeline
│   ├── transcribe_skill/  the "transcribe" skill: any single video or reel
│   ├── make_script_pdf.py turns a script into a clean PDF (Reel 1 style)
│   ├── requirements*.txt  Python packages (the -lock files = exact tested versions)
│   ├── setup_*.ps1/.sh    installs everything the tools need
│   └── cleanup_*.ps1/.sh  deletes the big rebuildable stuff (keeps your audio)
└── archive/
    ├── chats/             readable copies of every chat (kept up to date on every save)
    ├── session-export-*.zip            raw exports of the chats
    ├── chat1_thinkschool_working_files/ chat 1 scratch files (history only)
    ├── conversation_readable.md        older readable copy (stops on 21 Oct)
    └── handover_audit_2026-10-21_raw_output.txt  notes from the final check
```

**How to open a file without Claude:** on the GitHub website, click into the folder, then click the file. Markdown (`.md`) files show nicely formatted. For a `.html` brief or a PDF, click the file, then the **download** button (the down-arrow icon), then double-click the downloaded file.

---

## Part 3. What each chat was for (so you don't get confused)

### The 3 real chats (what you see in the Claude app sidebar)

| Chat | Title in the sidebar | Folder it was opened in | Session ID | Dates (2026) | What it did | Copy in this repo |
|---|---|---|---|---|---|---|
| **Chat 1** | "YouTube transcript extraction tool" | `C:\Sree\New folder\Code\New folder` (later deleted) | `aa4d0edc` | 1-8 Oct | Work phases 1-4 below (Think School), plus the Instagram reel transcript | Readable: `archive/chats/01_thinkschool_chat_2026-10-01_to_10-08.md`. Raw: `archive/session-export-chat1-aa4d0edc.zip` |
| **Chat 2** | "YouTube transcript extraction tool (fork)" | `Desktop\Transcription download` | `ff8235d6` | 1-20 Oct (starts as a copy of chat 1) | Rebuilt the lost Think School files; NukeIt transcripts; the long-form brief, up to your line-by-line Sun TV opening. Its last request (zigzag openings) was interrupted and finished in chat 3 | Readable: `archive/chats/02_nukeit_chat_2026-10-01_to_10-20.md`. Raw: `archive/session-export-chat2-ff8235d6.zip` |
| **Chat 3** | "YouTube transcript extraction tool (fork)" | same folder | `29da89a2` | 20-21 Oct | Zigzag openings, reels brief, scripting playbook, Reels 1-2, GitHub push, final check before cleanup | Readable: `archive/chats/03_nukeit_chat_2026-10-20_to_10-21.md`. Raw: `archive/session-export-chat3-29da89a2-final.zip` (the older `archive/session-export-2026-10-21.zip` stops at 18:43 on 21 Oct) |

- Chats 2 and 3 have the **same title**. Both repeat earlier messages, because each one started as a copy of the one before.
- The repo is always the **latest** state. Don't continue an old chat. Start a new chat in the repo folder with Prompt 2.

### Work phases (what was done, step by step)

| Phase | Chat | Goal | Result (where it is now) |
|---|---|---|---|
| **1. Think School transcripts** | 1 | Download transcripts of Think School's 200 latest solo case studies (10-40 min, no podcasts) safely | 199 transcripts: `channels/thinkschool/ThinkSchool_Transcripts_199.md` (#164 is age-restricted, see Part 10) |
| **2. Think School analysis** | 1 | Find the research and storytelling patterns behind Think School case studies, so you can build your own "research engine like Think School" | `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md`, `findings.md` (section 1.9 is the research-engine blueprint), `analysis_notes/` |
| **3. Claude Project files** | 1 | Pack everything into 2 full files for a Claude Project: 1 for transcripts, 1 for analysis and findings | `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md` (findings + index + per-video notes, about 83,000 words) and `channels/thinkschool/ThinkSchool_Transcripts_199.md` (all 199 transcripts, about 683,000 words) |
| **4. Runbook for a senior** | 1 | A file that lets anyone re-run the caption download from Claude Code without failing | `tools/youtube_captions/YouTube_Transcript_Runbook.md` |
| **Extra: Instagram reel** | 1 | Transcript of reel `DeLw2M6mx8n` | `other/instagram_reel_DeLw2M6mx8n_transcript.md` (lost with the old folder, recovered from the chat history on 21 Oct 2026) |
| **5. NukeIt long-form transcripts** | 2 | Accurate Tanglish transcripts of NukeIt's long videos (YouTube has no Tamil captions, so we built a Whisper pipeline) | All 12 talking videos covered (7 from our pipeline + 6 from Gemini, with 1 overlap): `channels/nukeit/transcripts/` (see its README) |
| **6. Long-form topic brief** | 2, finished in 3 | 6 new long-form topics the founder will love, in NukeIt style, fact-checked | `channels/nukeit/briefs/nukeit_topic_brief.html` (first version: `channels/nukeit/briefs/archive/`) |
| **7. Reels topic brief** | 3 | Study all 68 reels, then 6 fresh short-form topics | `channels/nukeit/briefs/nukeit_reels_brief.html` |
| **8. Scripting decode** | 3 | Line-by-line decode of how NukeIt writes: hook, curiosity, payoff, CTA | `channels/nukeit/playbook/nukeit_scripting_playbook.md` |
| **9. Reel scripts** | 3 | Reel 1 (Anirudh/Hukum) final; Reel 2 (Zoho) draft | `channels/nukeit/scripts/reels/` |
| **10. GitHub push** | 3 | Save everything here, free laptop space, make it usable from any account | This repo |
| **11. Final check (21 Oct)** | 3 | Check every request, every file and the new-device steps before local cleanup | The fixes in these guides; raw notes in `archive/handover_audit_2026-10-21_raw_output.txt` |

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
- Repeat topics NukeIt already covered, unless it is a clearly new angle or news hook (check `docs/STATS.md`, the transcripts and `channels/nukeit/research/longform_topic_backlog.md`).
- Reproduce song lyrics.
- Push passwords, API tokens, audio, or the big environments to GitHub.
- Delete anything on the laptop without asking you first.
- **Ever delete your audio, vocals, MP3s or any other audio or video file** (see Part 6).
- Use free proxy lists or browser cookies to get around YouTube blocks.

---

## Part 5. Using the tools again (transcribing new videos)

You only need this if you want **new** transcripts. Just ask Claude, for example: "Transcribe NukeIt's 3 newest long videos using our Tanglish pipeline". Claude will follow `tools/README.md`. Here is what happens behind the scenes.

### Which tool to use?

| You want | Use | Needs |
|---|---|---|
| Transcripts of an **English or Hindi** YouTube channel that has captions (like Think School) | `tools/youtube_captions/yt_transcripts.py` | Python 3.14. Optional Apify account (cloud, a few cents per 200 videos) if YouTube blocks your internet |
| Accurate transcripts of **Tamil/Tanglish** videos with no captions (like NukeIt) | `tools/tanglish_whisper/` | Python 3.14, ffmpeg, about 12 GB of free disk, and ideally an NVIDIA graphics card |
| **One single video or reel** (Instagram, X, YouTube and more), any language | `tools/transcribe_skill/` (see `tools/README.md`) | Python 3.14 and ffmpeg |

Python: use **3.14** (tested on 3.14.2). On a Mac, install Homebrew first (https://brew.sh), then Python and ffmpeg.

### What gets downloaded, and where (important for storage)

| Thing | Size | Where it goes | Is it on GitHub? |
|---|---|---|---|
| `.venv` (Whisper, yt-dlp, etc.) | about 2.4 GB | inside the repo folder on your computer | No (rebuilt by setup) |
| `.venv-demucs` (music remover) | about 4.4 GB | inside the repo folder on your computer | No (rebuilt by setup) |
| AI models | Whisper large-v3 about 3 GB + HTDemucs about 80 MB (+ Whisper medium about 1.5 GB, used only by tools/transcribe_skill; cache total 4.4 GB) | `C:\Users\<you>\.cache\huggingface` (Mac: `~/.cache/huggingface`) | No (downloads by itself on first run) |
| Downloaded video audio | about 7 MB per video | `work/audio/` inside the repo folder | No (kept on your computer) |
| Music-free vocals (WAV) | about 490 MB for 13 videos | `work/vocals/` inside the repo folder | No (kept on your computer) |
| **Transcripts (the result)** | small | `channels/nukeit/transcripts/` | **Yes**, save these to GitHub |

- Everything big lives **on your computer only**. GitHub stores just the small text results.
- The Oct 2026 audio and vocals (13 videos) are on the original laptop at `Desktop\Transcription download\audio` and `Desktop\Transcription download\vocals`. You chose to keep them. They are not on GitHub.

### Steps (Claude runs these for you)

1. **Setup** (one time): run `tools/setup_windows.ps1` on Windows or `bash tools/setup_mac_linux.sh` on Mac/Linux.
   - **Optional, topic finder API keys:** you run `tools/set_api_keys.ps1` yourself on that PC and type the Reddit and Instagram keys, which stay on that PC only. Then open a new terminal and test with `python .claude/skills/nukeit-topic-finder/scripts/api_listen.py`. Steps to get the keys: `.claude/skills/nukeit-topic-finder/references/api_setup.md` (Reddit must approve API access first).
2. **Transcribe:** follow `tools/README.md`. In short: list the videos, download the audio, remove the music, transcribe with Whisper, convert to Tanglish, then save to GitHub.
3. **Clean up:** run `tools/cleanup_windows.ps1` or `bash tools/cleanup_mac_linux.sh`. It deletes the two environments (about 2.4 GB + 4.4 GB) and keeps your audio, vocals and models unless you say otherwise. See Part 6.

The setup and cleanup scripts have not yet been run on a fresh computer. The first time, try one short video before a big batch.

---

## Part 6. How to clear space and caches safely (local cleanup)

Do these **only after** Claude confirms "everything is saved to GitHub".

### Never delete these (your decision, 21 Oct 2026)

They are **not** on GitHub. If they are deleted, they are gone.

- `Desktop\Transcription download\audio` (13 `.m4a` files + `urls.txt`, about 90 MB).
- `Desktop\Transcription download\vocals` (13 Demucs `.wav` files, about 490 MB).
- `Downloads\Nuke assets\auidos` (12 long-form video MP3s, about 158 MB).
- **Every other audio or video file** anywhere (`.mp3`, `.m4a`, `.wav`, `.flac`, `.mp4` and so on). Downloads also has unrelated ones, such as ElevenLabs voice files, "Ethir Neechal...mp3", "JAILER 2 ... Sun TV.mp4" and "Curiosity loop.mp4". Keep them all.
- **Never delete Downloads, Desktop or `AppData\Local\Temp\claude` as whole folders.** They hold other work too: Career Torch files, invoices, a contract, passport photos, and other projects' Claude sessions (`C--Sree-Codebasics-Motion`, `C--Sree-Claude-Edit`, `C--Users-sreev-91fm3um-Downloads-IShort`).

### How Claude decides what may be deleted (the delete list)

1. **Check the push.** `git status` must be clean, and no commit may be waiting to go to GitHub.
2. **Build the list, file by file.** A file goes on the list only if Claude has confirmed that the same content is on GitHub (an exact copy, or the same text). The big rebuildable items can also go on it: `.venv`, `.venv-demucs`, the model cache and the pip cache.
3. **Show you the final list** (each path and its size), and get a clear **yes** from you.
4. **Delete only the paths on the list.** Nothing else, and never a whole parent folder.
5. **Special case:** `Downloads\Nuke assets\Insta saved html` (about 40 MB) must never go to GitHub, because it holds Instagram login data. Its useful content is saved in `channels/nukeit/data/instagram_reels_grid_2026-10-20.tsv` and the profile snapshot in `docs/STATS.md`. Delete it only if you say yes to it by name.

### The steps

1. **Inside the repo folder:** run the cleanup script (Part 5, step 3).
   - By default it deletes only `.venv`, `.venv-demucs`, the scratch files in `work/` and `__pycache__`.
   - It never touches `work/audio` or `work/vocals` unless it is run with `-DeleteAudio` (Mac/Linux: `--delete-audio`).
   - Claude must ask you before using `-DeleteAudio` or `-DeleteModels`.
2. **Model cache** (`~/.cache/huggingface`): Whisper large-v3 about 3 GB + HTDemucs about 80 MB (+ Whisper medium about 1.5 GB, used only by tools/transcribe_skill; cache total 4.4 GB). The script keeps it unless it is run with `-DeleteModels` (Mac/Linux: `--delete-models`). The models download again by themselves when needed.

   **2b. pip download cache (optional):** Python keeps a copy of every package it downloaded (about 4.8 GB on the Oct 2026 laptop, in `%LOCALAPPDATA%\pip\Cache`). It is safe to delete; setup downloads again if needed. Claude runs `python -m pip cache purge` (Mac: `python3 -m pip cache purge`) after your yes.
3. **The whole repo folder on this computer:** if you won't work here for a while, you can delete it. GitHub keeps everything, and Prompt 1 brings it back. **But first move any audio out of `work/audio` and `work/vocals`**, because those are not on GitHub.
4. **Claude's chat history** (`C:\Users\<you>\.claude\projects\`): delete these folders **only after** all of these are on GitHub:
   - `archive/chats/01_thinkschool_chat_2026-10-01_to_10-08.md`, `02_nukeit_chat_2026-10-01_to_10-20.md` and `03_nukeit_chat_2026-10-20_to_10-21.md`;
   - the three session zips: `archive/session-export-chat1-aa4d0edc.zip`, `archive/session-export-chat2-ff8235d6.zip` and `archive/session-export-chat3-29da89a2-final.zip`.

   Only the folders of these 3 chats are covered (`C--Sree-New-folder-Code-New-folder` and `C--Users-sreev-91fm3um-Desktop-Transcription-download`). The FIRST one (`C--Sree-New-folder-Code-New-folder`) also holds one unrelated chat (`0501290e...`, a travel website chat) that is not archived here, so ask before deleting it. It also holds Claude's memory notes for this folder; the repo copy is in `docs/claude_memory/`. Ask Claude first: "Which Claude project folders can I safely delete?"

---

## Part 7. Day-to-day: saving and getting the latest

Always open **the same repo folder** (the one with `CLAUDE.md`) in the Code tab. Then say these to Claude in plain words:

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
3. Add these files to the Project:
   - **Easiest:** in the Project, click **+** (Add content), then **GitHub**. Connect your GitHub account, pick this repo, and tick the files below. This is simpler than downloading each file.
   - **If GitHub is not offered:** download each file from the GitHub website, then upload it.

   The files:
   - `channels/nukeit/playbook/nukeit_scripting_playbook.md` (most important);
   - `docs/claude_memory/nukeit-deliverable-preferences.md`;
   - `docs/STATS.md`;
   - `channels/nukeit/transcripts/reels_68_tanglish.txt`;
   - the long-form transcripts you need (in `channels/nukeit/transcripts/longform_tanglish/`);
   - the scripts in `channels/nukeit/scripts/reels/`, as examples of the voice.
4. **For Think School work** (a separate Project is best):
   - Add `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md` first, and start every question there. It already sums up every video.
   - Then add `channels/thinkschool/ThinkSchool_Transcripts_199.md`. It is very big (about 683,000 words), so ask about one video at a time, by its number or title (for example "video #057").
   - Use `channels/thinkschool/extra_versions/` only if the Project refuses the big file. Its `_40K` and `_context_optimized` files were not made in these chats (origin unknown; found in Downloads, dated 4 Oct 2026). Its `_first_version` file is an earlier copy of the analysis file.

---

## Part 9. Troubleshooting

| Problem | Fix |
|---|---|
| No **Code** tab in the Claude app | The Code tab needs a paid Claude plan. See Part 1, Step 1. |
| "Repository not found" when downloading | You're signed in to the wrong GitHub account, or you weren't invited. See Part 1, Step 2. |
| Signed in to the **wrong GitHub account** | Windows: open **Credential Manager**, then **Windows Credentials**, remove `git:https://github.com`, then run Prompt 1 again. Mac (or if you used GitHub CLI): type `gh auth logout`, then `gh auth login --web` in Terminal. |
| **No sign-in window** appears, or "could not read Username" | Common on a Mac. Install GitHub CLI and run `gh auth login --web`, then `gh auth setup-git`, in a Terminal you open yourself. See Part 1, Step 2. |
| Git asks for a password | GitHub no longer accepts passwords here. Use the browser sign-in pop-up, or GitHub CLI (Part 1, Step 2). |
| "Author identity unknown" or "Please tell me who you are" when saving | Git doesn't know your name on this computer. Claude asks you once for your name and email, and sets them for this repo only (Part 1, Step 3). |
| "git is not recognized" | Git isn't installed. See Part 1, Step 1, then restart the Claude app. |
| Claude can't find `CLAUDE.md`, or `git pull` says "not a git repository" | You opened the wrong folder. Open the folder that contains `CLAUDE.md`. |
| Claude says it **can't update a brief link**, or the link won't open | The claude.ai/artifact links (`3SnHc6sWvrtTCShXUDquBR`, `SDTHyRgXJN3i74oycje1iA`) belong to your **old** Claude account. From another account, Claude edits `channels/nukeit/briefs/*.html`, publishes it as a **new** page, updates `README.md` and the memory note, and pushes. Then **share the new link with the founder again**: the old link will not update, and it stops working if the old account is closed. Optional, before closing the old account: save the long-form page's older versions from its version history. |
| YouTube says "IpBlocked" or "429 Too Many Requests" | YouTube blocked your internet for a while. Stop. Wait a few hours, use another network, or use Apify (cloud). **Never** use free proxies or browser cookies. |
| Whisper is very slow | There's no NVIDIA GPU, so it runs on the CPU (about 10x slower). It should work (not yet tested). Run it overnight or use fewer videos. |
| "CUDA" or "cudnn" errors | Run the setup script again. It installs the GPU libraries inside `.venv`. |
| The `.html` brief shows as code on GitHub | Download it and double-click it, so it opens in your browser. |
| A push fails with "file too large" | A media file slipped in. Ask Claude: "remove the large file from the commit". |

---

## Part 10. What's next (open tasks)

1. **Ask which long-form picks the founder approved.** Some picks have a deadline:
   - Sun TV / Jailer 2: post by about 3 Nov, while Jailer 2 is in theatres.
   - Diwali discount: post by 1 Nov (Diwali is Sun 8 Nov).
   - CSK without Dhoni: post before the IPL auction (likely 15-16 Dec 2026).
   - Campa, MRF and Hatsun are timeless (no deadline).
   - Before scripting, re-check the Jailer 2 tracker numbers, the auction date, the MRF share price (checked 19 Oct) and the Aavin farmer price.
   - **CSK brief, your call (found 5 Nov):** the money map links Dhoni's 0 matches in 2026 to the ₹38 crore BCCI drop and the profit fall, but both numbers cover the 2023 to 2025 seasons (FY26 pays for IPL 2025, when Dhoni played). Claude can fix the money map and the opening line if you say yes. A draft script that states the timeline correctly is in `channels/nukeit/scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md`.
2. **Reel 2 (Zoho):** this is a draft. Read it, edit it, then ask Claude to make the PDF with the script PDF maker (same style as Reel 1, with Prabha as speaker and no colour highlight):
   `python tools/make_script_pdf.py <in.md> <out.pdf> --title "..." --subtitle "..."`
   (Claude runs it with the `.venv` Python, because it needs the reportlab package from setup.)
3. **Reel 1 open accuracy point:** Layer 1 says "So, Sun pictures dhan hukum ku owner." Sun Pictures owns the **recording** (the master), not the composition. Ask the user if they want a small wording fix, for example "So, Hukum recording-ku owner Sun Pictures." Never change the approved script without their yes. Claude's full Reel 1 review and the decision are in `channels/nukeit/scripts/reels/Reel1_review_notes.md` (earlier drafts: `channels/nukeit/scripts/reels/drafts/`).
4. **Reels 3-6:** write scripts for the remaining reels-brief topics (jewellery "wastage" line, Tirupati hair, pink tax, wedding cost vs education). Use the playbook and score each script on its 24-point checklist (20 or more to shoot). The original sources for pink tax and Tirupati hair are in `channels/nukeit/research/source_documents/`.
5. **Reserve reel topics** (already fact-checked; refresh the dates and numbers before use). Details are in the `verified` list of `channels/nukeit/research/reels_topic_research_and_factcheck.json`:
   - `tre-04`: an EMI that doesn't change isn't safe. If you don't choose, the bank keeps the EMI and extends the loan (about 11 more EMIs on a 20-year loan). It is disclosed, but easy to miss.
   - `tam-01`: why chicken prices crash during Purattasi and jump the week after.
   - `tre-08`: why tomato prices swing (the Cobweb Theorem: farmers sow from today's price, and the crop reaches the market months later). Pull fresh Agmarknet prices before quoting any number.
   - `pil-1`: per ₹100, PVR keeps about ₹56 of a ticket but about ₹79 of food and drinks (Q1 FY27). No ₹300 popcorn price was verified, so don't say it. Peg it to the Deepavali releases, because Reel 1 already uses Sun.
   - **Do not use `tre-02`** (Deepavali omni-bus fares): you dropped it because the founder had used it as an example.
6. **Long-form scripts:** expand the approved long-form picks (Sun TV, CSK, Campa, Diwali discount, MRF, Hatsun) into full scripts.
7. **Re-check fast-moving facts before shooting:** for example, the Anirudh and Kaviya Maran reception (21 Nov 2026) and any auction or fee dates.
8. **Think School (optional):** use the 13-step blueprint in `channels/thinkschool/findings.md` section 1.9 as the research engine for new topics (Prompt 12). Your "Case Study Machine" page is now in `channels/thinkschool/research_engine/Case_Study_Machine.html`.
9. **Before moving to a Claude account outside your current organisation:** export the two account-level skills `case-study-research-engine` and `case-study-script-writer`. They live in this Claude account, not on the laptop or in this repo, so they will not follow you. Save their text in `channels/thinkschool/research_engine/` and push.
10. **Opening words:** ask whether to restore the words the zigzag pass dropped from your dictated openings (see `channels/nukeit/briefs/longform_openings_user_text.md`).
11. **Missing items:**
    - Instagram reel `DeLw2M6mx8n` transcript: recovered 21 Oct 2026, see `other/instagram_reel_DeLw2M6mx8n_transcript.md`. Nothing to do.
    - The brand-quiz video `Y2C-jaKBiFU` has no transcript (it's a game format).
    - Think School **#164**, "How Israel-Palestine War could Shake the World Economy?" (https://www.youtube.com/watch?v=cT93a0ENcqg), has no transcript because it is age-restricted. The only way: open it while signed in to YouTube, click **...more**, then **Show transcript**, and copy the text. Then ask Claude to add it as #164 in `channels/thinkschool/ThinkSchool_Transcripts_199.md`. Never use cookies.
11. **Keep this repo updated:** after each new brief or script, say "save to GitHub".
