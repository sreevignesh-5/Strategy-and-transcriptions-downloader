# CLAUDE.md: instructions for any Claude session that opens this repo

Claude Code loads this file automatically at the start of a session when the folder opened in the Code tab is the repo itself (the folder that contains this file). Always open that folder. Follow this file every time.

## Every session (do this each time)

**At the start:**
1. Run `git pull` to get the latest work.
2. Read the memory notes in `docs/claude_memory/` (they also load through the import lines in section 2).
3. Run `git status`. If anything is unsaved, tell the user in one line.

**After EVERY change** (user's standing rule, 23 Oct 2026; do not wait for "the end", do not ask):
1. Save the change in the right file. Add a dated entry to `docs/PROJECT_HISTORY.md` for anything meaningful: what the user asked, what was made (with file paths), and the open tasks.
2. If the user corrected you or gave a new preference, add it to section 3 of this file AND to `docs/claude_memory/` (and to your local memory folder). Chat history does not move between Claude accounts, so this repo is the only memory that does.
3. Refresh the chat copies: `python tools/export_chat.py` (add `--sessions-dir ~/.claude/projects/<slug>` if the opened folder is not the repo). This writes readable copies of the chats into `archive/chats/`.
4. Commit and push (section 5), then confirm in one line, for example: "Saved to GitHub."

**Channels:** every channel has its own folder in `channels/` (`nukeit/`, `thinkschool/`, ...). When the user gives a new channel, copy `channels/_template/` to `channels/<channel-name>/`, fill its README, add a row to `channels/README.md`, and keep all of that channel's files inside its folder. Shared tools stay in `tools/`, shared docs in `docs/`. **When the user wants a new channel's transcripts, research skill or script skill, follow `docs/NEW_CHANNEL_PIPELINE.md` end to end** (transcripts, decode with `channel-strategy-brain`, `tools/new_channel_skills.py`, build, 2-pattern test, `channels/skills_registry.json`, `build_snapshots.py`, `build_zip.py`, save, send the zip). The user only gives the channel and its link.

**Where new work goes (user rule, 11 Nov 2026).** Three top-level folders, each with its own README rules, template and index:
- `Strategy/`: every piece of strategy work (positioning, pillars, growth plans, competitor and market research, expert playbooks). When strategy work is done, **only this folder grows**. New work goes in `Strategy/<scope>/<YYYY-MM-DD>_<short-name>/` (copy `Strategy/_template/`), plus one row in the index in `Strategy/README.md`.
- `Operations/`: execution and operational plans that carry out a strategy (calendars, checklists, SOPs, roles, trackers). Copy `Operations/_template/`.
- `Automations/`: content automations, run from there (`python Automations/<name>/run.py`). Copy `Automations/_template/`. Scripts find the repo with `Automations/_shared/repo_context.py`.

Channel raw material (transcripts, briefs, scripts, channel numbers) still goes in `channels/<channel>/`.

**The repo must work under any owner or name (user rule, 11 Nov 2026).**
- Use relative links in docs.
- Never type the owner name, the repo name or a computer's folder path in code or workflows. Use `repo_context.py` in scripts, and `${{ github.repository }}` in workflows.
- Find the remote with `git remote get-url origin`.

## 1. What this repo is

This is the cloud home of one person's content-strategy work, so the work survives when local files are cleaned up and can be picked up from any computer or Claude account.

1. **NukeIt** (main project). A Tamil (Tanglish) YouTube + Instagram channel doing data-driven business, money, economics, marketing-psychology and trending explainers.
   - YouTube: @NukeIt_Official
   - Instagram: @nuke.it._
   - The user researches topics and writes scripts, then pitches them to NukeIt's founder.
2. **Think School research** (earlier project). 199 case-study transcripts, an analysis of how Think School builds case studies, and the user's goal of a "research engine like Think School".
3. **Tools:**
   - **YouTube captions** (`tools/youtube_captions/`): fast and cloud-friendly, for channels that have captions.
   - **Tanglish Whisper pipeline** (`tools/tanglish_whisper/`): accurate speech-to-text for Tamil/Tanglish videos.
   - **Single video or reel transcriber** (`tools/transcribe_skill/`): one URL at a time, any language (YouTube, Instagram and more). To use it as a Claude skill on a new computer, copy the folder to `~/.claude/skills/transcribe/`.
4. **Channel skills** (`.claude/skills/`, built 5 Nov 2026; they load automatically when this folder is opened in Claude Code): `nukeit-research` + `nukeit-script`, `epaphra-research` + `epaphra-script`, `thinkschool-research` + `thinkschool-script` (v3), `kallaway-research` + `kallaway-script` (added 10 Nov 2026; Kallaway Marketing's English method, scripts written in Tanglish for the user's own channel), and `channel-strategy-brain` (decodes any new channel and builds its skills and mission page). `nukeit-topic-finder` (added 14 Nov 2026) finds and ranks NukeIt topics on 3 routes, predicts if a trend lasts to publish day, logs every prediction and retrains on our YouTube Studio exports; runs are saved in `channels/nukeit/research/topic_finder/` and pages in `channels/nukeit/briefs/topic_finder/`. Use them for every topic, research and script job for these channels.

The user is not technical and does not use Git. **You (Claude) handle all Git and setup work for them**, explain things in very simple words, and guide them step by step.

**Where things are** (the full map is in `docs/MASTER_GUIDE.md` Part 2):
- `Strategy/`: all strategy work, one dated folder per strategy, with an index in `Strategy/README.md`. The first one is `Strategy/nukeit/2026-11-11_growth-strategy/`: the NukeIt growth plan and the competitor map (HTML), the research reports, data and sources. The short founder version is `NukeIt_6_Month_Strategy.html` in the same folder.
- `Operations/`: execution and operational plans. First one: `Operations/general/2026-11-11_strategist-role-time-split/` (the user's Clause 4 duties, how often each is done, and the share of time). The NukeIt six-month action points (Sree's actions and the delegated actions, 14 Nov 2026) are in `Operations/nukeit/2026-11-14_six-month-action-points/`.
- `Automations/`: content automations. Nothing is built yet. The planned ones (12, with a free stack and the trend-scan rules) are in `Automations/BACKLOG.md`. Build one only when the user asks.
- `channels/nukeit/briefs/`: the long-form and reels briefs (HTML). Older versions are in `channels/nukeit/briefs/archive/`.
- `channels/nukeit/playbook/`: the scripting playbook, the long-form decode notes and the mission page (`nukeit_mission_page.html`). Epaphra's mission page: `channels/epaphraa/playbook/epaphra_mission_page.html`. Kallaway's: `channels/kallaway/playbook/kallaway_mission_page.html`.
- `channels/<ch>/research/skill_decode/`: the word-by-word forensics of every transcript and the verification logs behind the skills. `docs/skill_build_log/`: how the skills were built (`test_runs.md`: the end-to-end tests).
- `channels/<ch>/research/dossiers/`: research dossiers and claim logs made with the skills (first ones: the 5 Nov 2026 test runs).
- `channels/nukeit/scripts/reels/`: reel scripts (Reel 1 final, Reel 2 draft).
- `channels/nukeit/transcripts/` and `channels/nukeit/data/`: the channel's transcripts and numbers.
- `channels/nukeit/research/`: fact-check logs, the full reels workflow output, `source_documents/` (downloaded PDFs and data behind the research) and `analysis_scripts/`.
- `channels/thinkschool/`: the Think School files (see `docs/claude_memory/thinkschool-research.md`).
- `other/`: the recovered Instagram reel transcript (`DeLw2M6mx8n`).
- `channels/README.md` and `channels/_template/`: the channel list and the starter folder for new channels.
- `docs/NEW_CHANNEL_PIPELINE.md`: the rulebook for any new channel, from transcripts to finished skills. `channels/skills_registry.json`: every channel and its skills (the build tools read it). `tools/new_channel_skills.py`: starts a new channel's skills. `tools/skill_kit/`: master copies of the channel-neutral skill tools.
- `deliverables/channel_skills_master_2026-11-05.zip`: the one-download zip of all 7 skills (plus Claude-app upload zips, mission pages, sample briefs and scripts, install README). Rebuild after skill changes: `python3 docs/skill_build_log/master_v2/build_snapshots.py`, then `build_zip.py`. Master v2 logs: `docs/skill_build_log/master_v2/`.
- `archive/chats/`: readable copies of every chat (refreshed on every save by `tools/export_chat.py`). `archive/*.zip`: the raw session exports.
- `tools/`: the tools above, setup and cleanup scripts, and the exact package versions that worked.

## 2. Read these first (in this order)

1. `docs/MASTER_GUIDE.md`: the beginner guide (what is where, what to do).
2. `docs/claude_memory/`: your memory from earlier sessions. Treat it as true background.
3. `channels/nukeit/playbook/nukeit_scripting_playbook.md`: read before writing ANY NukeIt script.
4. `docs/PROJECT_HISTORY.md`: what was done, when, why, and what is next.
5. `docs/STATS.md`: the key numbers.
6. For Think School work: `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md` first.

### Memory: keep the repo copy and your local copy in sync

- `docs/claude_memory/` is the **master copy** of Claude's memory. Files:
  - `MEMORY.md` (the index);
  - `nukeit-project-context.md`, `nukeit-deliverable-preferences.md`, `nukeit-scripting-playbook.md`, `nukeit-github-repo.md`;
  - `thinkschool-research.md`.
- Your local memory folder is `~/.claude/projects/<slug>/memory/` (Windows: `C:\Users\<you>\.claude\projects\<slug>\memory\`).
  - The slug is the full path of the opened folder, with every character that is not a letter or digit replaced by `-`.
  - Example: `C:\Users\Sree\Documents\NukeIt` becomes `C--Users-Sree-Documents-NukeIt`. On a Mac, `/Users/sree/NukeIt` becomes `-Users-sree-NukeIt`.
  - The original laptop used `C--Users-sreev-91fm3um-Desktop-Transcription-download`.
- If the local folder is empty or missing, copy all the files above into it (`MEMORY.md` included).
- Whenever you add or change a memory, make the same edit in `docs/claude_memory/` (and its `MEMORY.md` index), then commit and push. That way the next Claude account gets it.
- Tell the user to open this same folder every time. A different folder means a different, empty memory folder.

These import lines load the notes into every session, even when auto-memory is off:

@docs/claude_memory/nukeit-project-context.md
@docs/claude_memory/nukeit-deliverable-preferences.md
@docs/claude_memory/nukeit-scripting-playbook.md
@docs/claude_memory/nukeit-github-repo.md
@docs/claude_memory/thinkschool-research.md
@docs/claude_memory/repo-folders.md
@docs/claude_memory/strategist-role.md
@docs/claude_memory/nukeit-topic-finder.md

## 3. How the user wants work delivered (learned from their corrections)

### General
- **Voice:** write as "we/our", speaking to the NukeIt founder as a teammate. Never "his/he". No "pick any". No long intros.
- **Simple:** very short, point-wise, easy English a 10-year-old can follow.
- **Chat replies:** very short and simple (a few lines) unless the user asks for detail.
- **Every number** needs a source link. Mark tracker, estimate or single-source numbers. Never present rumours as fact.
- **No em dashes or en dashes** anywhere. No emojis or icons in page layouts (they look "AI"); use clean centred text instead.
- **Precision:** name things exactly (cricket teams by league; exact dated events).
- **Cinema references:** add Tamil cinema references only when factual.
- **New deliverable type, new page:** e.g. the reels brief is separate from the long-form brief.
- **When the user rewrites text:** apply their version, fix only spelling and facts, and say exactly what you changed.
- **Never** reproduce song lyrics. Never write stock "buy" calls; add "not investment advice" where money is discussed.
- **Folders by kind of work (11 Nov 2026):** strategy in `Strategy/`, execution and operational plans in `Operations/`, content automations in `Automations/`. Strategy work grows only `Strategy/`. See "Where new work goes" at the top.
- **Automations are planned, not built (11 Nov 2026):** keep ideas in `Automations/BACKLOG.md` and build only when the user asks. Use the free stack only: the Claude plan, GitHub Actions, a free YouTube Data API key, Apify's free credit and Looker Studio.
- **Trend scans (11 Nov 2026):** keep only topics that fit our 4 pillars and pass the topic filter. If none fit, say "No topic for today" and never pad the list. Full rules: `Automations/BACKLOG.md`, #7.
- **Chat tables (11 Nov 2026):** when the user asks for a table in chat, give just the simple table, without extra sections.
- **Founder documents (14 Nov 2026):** when the user needs documents for Prabha (NukeIt's founder and channel owner), make separate short pages:
  - the strategy only, with the data points and no action points;
  - Sree's action points by time;
  - the delegated action points by person (name Prabha; name Claude as the research assistant).
  - Write them like a conversation ("I" is Sree, "we" is the channel), in very simple English, point by point.
  - In the strategy page, each strategy point lists the exact things we do (numbered steps where order matters), a one-line plain explanation where a 10-year-old would need it, and the why.
  - When the user asks to fix one section, change only that section and the numbers that depend on it. Keep the wording.
  - Model: `NukeIt_6_Month_Strategy.html` in the strategy folder and `Operations/nukeit/2026-11-14_six-month-action-points/`.
- **Owner-proof repo (11 Nov 2026):** everything must keep working if the repo is renamed or moves to another owner. Use relative links, no typed owner or repo names in code or workflows, and `Automations/_shared/repo_context.py` for paths.

### Working style
- **Big work** (topics, briefs, research, decodes):
  - read all the source material in full first (every transcript, every word), understand it, then act;
  - if the request is unclear, restate it before starting;
  - research from several independent angles, score with independent judges, and fact-check every pick in a separate, skeptical pass;
  - go round 3-4 times before showing the user, and look at both sides;
  - say plainly what is evidence and what is your judgment;
  - depth beats speed here: take the time and effort needed.
  - **one agent only while building** (user rule, 5 Nov 2026, clarified the same day): when Claude does big creation work (decodes, skill builds, research for the user), do it in this one session, step by step. Do NOT spawn subagents or parallel agents; they burn tokens too fast. Time is fine (8 to 9 hours is OK); tokens are not. **Never skip or shorten a step to save tokens**: the user wants the full request done with 100% accuracy. Save tokens by working smarter (extract with scripts, read summaries before full files, write results to disk once, keep web searches focused), never by doing less. The skills themselves (`.claude/skills/`) run at full strength when the user uses them later.
- **Research hard rules (user rule, 5 Nov 2026; research runs in Claude Code):** every Deep Research run takes 60 to 120 minutes, set by research type and category (the table is in each research skill's HARD RULES; heavy topics such as money, policy, law and history take longer), and never stops early or idles. Every claim is checked 3 to 5 times against independent sources (5 for hook, title and payoff numbers, including the original document). If sources disagree, keep searching until the original settles it; if it is still not clear, or wrong, eliminate it. Only verified claims go into the brief or the script. `research_guard.py`, `make_brief.py` and `check_script.py` enforce this in code. After a refusal (HOLD) it must do the real work at once (the printed DO NOW list: more checks, originals, conflicts, stories, the other side); it never waits, sleeps or ends the turn to come back later. The clock counts only worked minutes (a gap over 6 minutes between logged actions is idle), and at least half of the logged actions must be real checks (user rule, 5 Nov 2026).
- **Small fixes** (layout, wording, a PDF): do them fast, change nothing else, and list exactly what changed.

### Topics
- **Topic mix:** each brief mixes NOW topics (tied to a dated news peg or festival, with a posting window) and TIMELESS ones (like Campa Cola). Label each NOW or TIMELESS. Every pick is a different subject area, to match the channel's variety.
- **No repeats:** don't redo a subject NukeIt already made, unless it comes with a clearly new angle or a fresh news hook (e.g. Sun TV through the Anirudh and Kaviya Maran wedding). Check `docs/STATS.md` and the transcripts.
- **Before pitching:** follow `channels/nukeit/playbook/topic_selection_method.md` and check `channels/nukeit/research/longform_topic_backlog.md` (picked, backups, reserves, dropped, and DO NOT PITCH, such as the Diwali omni-bus fares, which the founder used as his own example).
- **Angles** flip something familiar ("X is not Y, it's Z"), told in layman terms.
- **Titles** copy NukeIt's own title templates:
  - "X Is NOT Y 😳 It's a ₹… Empire #tamil"
  - "This One Family Controls…!"
  - "Don't Buy X Until You Know This One Thing"
  - "Can X REALLY…? 😳 #tamil"
  - "The Truth About X Nobody Explains | In Tamil"

### Briefs
- **Long-form brief** (model: `channels/nukeit/briefs/nukeit_topic_brief.html`):
  - Top line: "N tied to this month's news, N timeless. Every number checked on <date>." Then a numbered list, each pick tagged NOW (with its posting window) or TIMELESS.
  - Each card, in this order: 2 titles from NukeIt's templates; Why this topic (first line "Strategy: ...", then 1-2 lines citing our own video or Short views); Why now (dated news); Why Tamil people will click (data, not guesses); The angle (one line); Opening; Money map; Video flow; Numbers (checked); Careful.
  - **Opening:** Tanglish, NukeIt's opening rhythm line by line, zigzag, ending "Let's Nuke It!".
  - **Money map:** 4-6 plain boxes in a cause-and-effect chain, each a short label plus one number. Plain centred text: no icons, emojis, logos or extra words.
  - **Video flow:** 7-8 one-line steps joined by "But" and "So", so a 10-year-old sees how each step leads to the next.
  - **Numbers:** each with a source link and a tracker, estimate or single-source tag. **Careful:** one line in "we should..." voice.
  - End the page with an "Also checked (backups)" section.
- **Reels brief** (model: `channels/nukeit/briefs/nukeit_reels_brief.html`): for each pick, only topic, angle, why this, why now, story flow, checked numbers and a careful line, plus the NOW/TIMELESS tag and the format (e.g. "Swetha skit"). No titles, no money map. 2-3 pages in total.
- **Revising a brief:** keep the same size and layout. Change only what was asked.
- **Before publishing:** render the page at desktop width and phone width and look at it (bold "But / So" words once broke the video-flow layout). If you cannot preview it, say so.
- **Zigzag** means: join the first two short sentences into one long line, then a short punch line, and keep alternating long and short lines.

### Scripts
- **Format:** **Hook**, then **Layer 1: <short name>** to **Layer N: <short name>**, then **Payoff**. Crisp and info-packed, no unnecessary details, in NukeIt's own wording. Reference: `channels/nukeit/scripts/reels/Reel1_Anirudh_Hukum_Script.md`.
- **Lines:** Tanglish, one punchy line per row, zigzag line lengths, blank lines between beats.
- **Natural Tanglish:** check the wording against how Tamil people really write online (Tamil Reddit, Instagram comments). Avoid literal translations.
- **Speakers:** in our scripts the host is labelled **Prabha** (never "Host"; user correction, 20 Oct 2026) and the second voice is **Swetha**. NukeIt's own published reels use Swetha and Prasanna. Still use Prabha + Swetha in new scripts, including the reels-brief cards labelled "Prasanna skit", unless the user says otherwise.
- **Claude's drafts start from the playbook checklist** (score on its 24 points; 20 or more means shoot):
  - a guess ladder killed by about 8 seconds ("[Guess]-aa? Illa,");
  - a follow ask after the first reveal;
  - 3-4 checked numbers;
  - one everyday analogy;
  - one named idea;
  - a value payoff before the jokes;
  - a "share to that friend who…" line.
- **The user has final say.** When they cut something, never add it back unasked. Mention it once, in a "what's missing" list, only if they ask.
- **Approved scripts stay exactly as written,** even when they skip checklist items. Reel 1 is the example: see `channels/nukeit/scripts/reels/Reel1_review_notes.md` (the review points, the user's decision, and one open accuracy point to offer, not apply).
- **Script PDFs:** headings only, no colour highlight, speaker "Prabha".

## 4. Facts and research rules

- Check every claim on the web with dated, reliable sources before it goes into a brief or script. Today's date matters; re-check fast-moving items (auction dates, fee start dates, box office).
- Keep a short fact log (claim, number, date, source URL, status). The logs so far:
  - **Reels:** `channels/nukeit/research/reels_topic_research_and_factcheck.json` (the full workflow output is `reels_workflow_full_result_2026-10-20.json`).
  - **Long-form:** `channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md`. Its DO NOT SAY list (claims that failed the checks) comes first. Read it before writing any long-form script.
  - **Each script** keeps its own "Fact notes" section.
- Downloaded source documents are in `channels/nukeit/research/source_documents/`. The scripts that analysed them are in `channels/nukeit/research/analysis_scripts/`.
- Use the user's own transcripts as the reference for NukeIt's voice.
- **The method that worked (Oct 2026), reuse it for big topic work:**
  - Long-form: 4 rounds (a long list from 3 trend scans; a score of 1-5 on 8 tests; one pick per area with a NOW + TIMELESS mix; parallel fact-checks). Details: `channels/nukeit/playbook/topic_selection_method.md`.
  - Reels: 23 agents (4 research scans, 4 ideation teams, 3 judges and a final pick, then a skeptical fact-check of the 6 picks and 5 reserves).

- Reels channel decode and trends (readable; Mosseri ranking signals, peer scrape, the only record of the Apify datasets): `channels/nukeit/research/reels_channel_decode_and_trends.md`.

## 5. Git rules (you do this for the user)

- After any meaningful change, **save it to GitHub:** `git add`, then `git commit` with a clear message, then `git push`. Tell the user in one line that it is saved.
- **First commit on a new computer:** run `git config user.name` in the repo. If it is empty, ask the user once which name and email to use (earlier commits used the name "Sree Vignesh"). Then set them for this repo only: `git config user.name "<name>"` and `git config user.email "<email>"`.
- **Sign-in:**
  - Windows: Git for Windows opens a GitHub sign-in window. Tell the user to click "Sign in with your browser", then "Authorize".
  - Mac, or no window appears: you cannot type into a login. Ask the user to install GitHub CLI (https://cli.github.com), then run `gh auth login --web` and `gh auth setup-git` in a Terminal they open themselves. Steps: `docs/MASTER_GUIDE.md` Part 1.
- **Never commit:**
  - `.venv*` folders, `audio/`, `vocals/`, `work/`, `.m4a`/`.wav`/`.mp3`/`.mp4` media;
  - model caches;
  - API tokens or passwords;
  - saved Instagram HTML pages (they hold login session data);
  - any file over 50 MB.

  `.gitignore` already blocks most of these.
- **Before deleting local files or caches:** confirm the work is pushed (`git status` clean, nothing ahead of `origin/main`), show the user the exact list, and wait for a clear yes. Follow section 7.
- **Remote:** never assume it. Run `git remote get-url origin`, or `python Automations/_shared/repo_context.py` for the owner, name, address and branch.
  - On 11 Nov 2026 it was `https://github.com/sreevignesh5/Strategy-and-transcriptions-downloader` (private), branch `main`.
  - It was renamed from `Nuke-strategy-and-transcriptions-downloader` on 10 Nov 2026.
- **If the repo is renamed or moves to a new owner:**
  - GitHub redirects the old address.
  - In each clone, still run `git remote set-url origin <new address>` once.
  - Re-add any repository secrets (for example `APIFY_TOKEN`) if they did not move.
  - Nothing else needs changing: links are relative and scripts find the repo by themselves.

### Published pages (claude.ai artifacts)
- The links in README "Live pages" belong to the ORIGINAL Claude account: long-form `https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR` and reels `https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA`. Other accounts cannot update them.
- The three founder pages of 14 Nov 2026 (6-month strategy, Sree's action points, team action points) are listed in README "Live pages for Prabha". They belong to the account that published them that day. The same rules apply: the repo HTML is the source of truth, and a change from another account means new links.
- The HTML in `channels/nukeit/briefs/` is the source of truth. To change a brief from another account:
  1. edit the HTML in `channels/nukeit/briefs/` and push;
  2. publish it as a NEW artifact;
  3. put the new link in README "Live pages" and in `docs/claude_memory/nukeit-project-context.md`, then push again;
  4. remind the user to share the new page with the founder from the page's Share menu. The founder's old link will not update, and it stops working if the old account is closed.
- Optional, before the old account is closed: export the long-form page's earlier versions from its version history.

## 6. Tools: setup, use, cleanup

Full steps are in `tools/README.md`. In short:

- **Setup:** Windows `tools/setup_windows.ps1`; Mac/Linux `tools/setup_mac_linux.sh`.
  - It creates `.venv` (Whisper, yt-dlp etc.) and `.venv-demucs` (voice separation).
  - It needs ffmpeg and **Python 3.14** (tested on 3.14.2). Don't use 3.15 or newer until the packages support it.
  - Windows: install the Python install manager from python.org, run `py install 3.14`, then use `py -3.14`. Mac: install Homebrew (https://brew.sh), then `brew install python@3.14 ffmpeg`.
  - The exact package versions that worked (pip freeze, Python 3.14.2, Windows) are in `tools/requirements-lock.txt` and `tools/requirements-demucs-lock.txt`. If a fresh install breaks, install from these.
- **Models are NOT in GitHub.** They download from Hugging Face to `~/.cache/huggingface/hub` the first time you run:
  - Whisper large-v3: about 3 GB;
  - HTDemucs: about 80 MB.

  The cache can also hold faster-whisper-medium (about 1.5 GB). The Tanglish pipeline does not use it; the single-video transcriber (`tools/transcribe_skill/`) uses it by default. On the old laptop the cache total was 4.4 GB.
- **Working files** go in `work/` (Git ignores it): audio in `work/audio/`, music-free vocals in `work/vocals/`. Final text goes in `channels/nukeit/transcripts/`.
- **One video or reel:** use `tools/transcribe_skill/` (see `tools/README.md`).
- **Cleanup when done:** `tools/cleanup_windows.ps1` or `tools/cleanup_mac_linux.sh`. Push the work first.
  - By default they delete only `.venv`, `.venv-demucs`, the scratch files in `work/` (never `work/audio/` or `work/vocals/`) and `__pycache__`.
  - The AI models (`-DeleteModels` / `--delete-models`) and the pip download cache (`-PurgePipCache` / `--purge-pip-cache`; fallback `py -m pip cache purge`; about 4.8 GB on the old laptop) are removed only with these explicit options. The script header lists them. Ask the user first, and use an option only after a clear yes.
  - Try `-DryRun` / `--dry-run` first to show the user what would go.
- **Branch check:** run `git rev-parse --abbrev-ref HEAD` at the start. If it is not `main` (for example a `claude/...` worktree branch), tell the user in one line. When saving, run `git fetch origin`, `git rebase origin/main`, `git push origin HEAD:main`. Never leave work only on a side branch.
  - Never use `-DeleteAudio` / `--delete-audio` unless the user, in their own words, asks to delete audio (see section 7).

### Safety rules for downloads and tools
- Never use free proxy lists or browser cookies.
- If YouTube blocks the IP (IpBlocked / HTTP 429), stop. Use Apify (cloud), a different network, or wait.
- **Paid runs** (Apify or similar): tell the user the expected cost and wait for a yes. Cap every run (we capped Apify runs at $0.10; the script's `--max-usd` default is $1).
- **Fallbacks:** try each fallback method once, then stop and report. Never loop retries (the user's rule).
- **Age-restricted or sign-in-only videos:** never use cookies. List them and give the user the manual route: open the video while signed in, click "...more", then "Show transcript", then copy the text. Think School #164 is one of these.
- **Third-party tools:** read the code before installing or running anything from GitHub or Reddit. Refuse tools that send traffic through free proxies (we rejected `roundyyy/yt-bulk-subtitles-downloader` for this).
- **Dry-run first:** run with `--list-only` and show the user the chosen videos before downloading.
- **Bulk results** go straight to disk. Never paste whole transcripts into the chat.
- Never print or commit API tokens. Set them only for the session.

## 7. Don'ts

- **Never delete audio, vocals or any media.** The user decided on 21 Oct 2026 to keep them, and they are NOT on GitHub. On the original Windows laptop (user folder `C:\Users\sreev_91fm3um\`):
  - `Desktop\Transcription download\audio\` (13 .m4a files + urls.txt, about 90 MB);
  - `Desktop\Transcription download\vocals\` (13 Demucs .wav files, about 490 MB);
  - `Downloads\Nuke assets\auidos\` (12 long-form video MP3s, about 158 MB; the folder name really is spelled "auidos");
  - on any computer: `work/audio/` and `work/vocals/` in this repo, and any .mp3, .m4a, .wav, .mp4 or other audio or video file.
- Don't delete anything local without showing the user the exact list and getting a clear yes. Never delete whole folders such as Downloads, Desktop or `AppData\Local\Temp\claude`: they hold other projects.
- Don't rewrite the user's approved text without saying so.
- Don't add back sections or script items they removed, such as "how these were picked" or long reasoning.
- Don't invent numbers. Don't call rumours facts.
- Don't push secrets, media or environments.
