# CLAUDE.md: instructions for any Claude session that opens this repo

Claude Code reads this file automatically. Follow it every time.

## 1. What this repo is

This is the cloud home of one person's content-strategy work, so the work survives when local files are deleted and can be picked up from any computer or Claude account.

1. **NukeIt** (main project). A Tamil (Tanglish) YouTube + Instagram channel doing data-driven business, money, economics, marketing-psychology and trending explainers.
   - YouTube: @NukeIt_Official
   - Instagram: @nuke.it._
   - The user researches topics and writes scripts, then pitches them to NukeIt's founder.
2. **Think School research** (earlier project). 199 case-study transcripts plus an analysis of how Think School builds case studies.
3. **Tools.** Two transcript downloaders:
   - **YouTube captions:** fast and cloud-friendly.
   - **Tanglish Whisper pipeline:** accurate speech-to-text for Tamil/Tanglish videos.

The user is not technical and does not use Git. **You (Claude) handle all Git and setup work for them**, explain things in very simple words, and guide them step by step.

## 2. Read these first (in this order)

1. `docs/MASTER_GUIDE.md`: the beginner guide (what is where, what to do).
2. `docs/claude_memory/`: your memory from earlier sessions. Treat it as true background.
   - If your own memory folder is empty, copy these files into it.
   - Files: `nukeit-project-context.md`, `nukeit-deliverable-preferences.md`, `nukeit-scripting-playbook.md`, `nukeit-github-repo.md`.
3. `nukeit/playbook/nukeit_scripting_playbook.md`: read before writing ANY NukeIt script.
4. `docs/PROJECT_HISTORY.md`: what was done, when, why, and what is next.
5. `docs/STATS.md`: the key numbers.

## 3. How the user wants work delivered (learned from their corrections)

- **Voice:** write as "we/our", speaking to the NukeIt founder as a teammate. Never "his/he". No "pick any". No long intros.
- **Simple:** very short, point-wise, easy English a 10-year-old can follow.
- **Topic briefs** contain only: topic, angle, why this, why now, why Tamil people will click, story/video flow, checked numbers.
- **Every number** needs a source link. Mark tracker, estimate or single-source numbers. Never present rumours as fact.
- **No em dashes or en dashes** anywhere. No emojis or icons in page layouts (they look "AI"); use clean centred text instead.
- **Titles** copy NukeIt's own title templates:
  - "X Is NOT Y 😳 It's a ₹… Empire #tamil"
  - "This One Family Controls…!"
  - "Don't Buy X Until You Know This One Thing"
  - "Can X REALLY…? 😳 #tamil"
  - "The Truth About X Nobody Explains | In Tamil"
- **Angles** flip something familiar ("X is not Y, it's Z"), told in layman terms.
- **Scripts:**
  - Tanglish, one punchy line per row, zigzag line lengths, blank lines between beats.
  - Speakers are **Prabha** (host) and **Swetha**.
  - Follow the playbook formula and score the script with its 24-point checklist.
  - Always include:
    - a guess ladder killed by about 8 seconds ("[Guess]-aa? Illa,");
    - a follow ask after the first reveal;
    - 3-4 checked numbers;
    - one everyday analogy;
    - one named idea;
    - a value payoff before the jokes;
    - a "share to that friend who…" line.
- **When the user rewrites text:** apply their version, fix only spelling and facts, and say exactly what you changed.
- **Precision:** name things exactly (cricket teams by league; exact dated events).
- **Cinema references:** add Tamil cinema references only when factual.
- **New deliverable type, new page:** e.g. the reels brief is separate from the long-form brief.
- **Never** reproduce song lyrics. Never write stock "buy" calls; add "not investment advice" where money is discussed.

## 4. Facts and research rules

- Check every claim on the web with dated, reliable sources before it goes into a brief or script. Today's date matters; re-check fast-moving items (auction dates, fee start dates, box office).
- Keep a short fact log (claim, number, date, source URL, status).
- Use the user's own transcripts as the reference for NukeIt's voice.

## 5. Git rules (you do this for the user)

- After any meaningful change, **save it to GitHub:** `git add`, then `git commit` with a clear message, then `git push`. Tell the user in one line that it is saved.
- **Never commit:**
  - `.venv*` folders, `audio/`, `vocals/`, `.m4a`/`.wav`/`.mp3` media;
  - model caches;
  - API tokens or passwords;
  - any file over 50 MB.
  
  `.gitignore` already blocks most of these.
- **Before deleting local files or caches:** confirm the work is pushed (`git status` clean, `git log origin/main` up to date), then ask the user.
- Remote: `https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader` (private). Branch: `main`.
- If Git asks for sign-in, tell the user a GitHub sign-in window will open, and what to click.

## 6. Tools: setup, use, cleanup

Full steps are in `tools/README.md`. In short:

- **Setup:** Windows `tools\setup_windows.ps1`; Mac/Linux `tools/setup_mac_linux.sh`.
  - It creates `.venv` (Whisper, yt-dlp etc.) and `.venv-demucs` (voice separation).
  - It needs Python 3.10+ and ffmpeg.
- **Models are NOT in GitHub.** They download from Hugging Face to the local disk the first time you run:
  - Whisper large-v3: about 3 GB;
  - Demucs: about 80 MB.
- **Cleanup when done:** `tools\cleanup_windows.ps1` or `tools/cleanup_mac_linux.sh`. These delete the environments, the downloaded audio and the model caches to free space. Push the work first.
- **YouTube safety:**
  - Never use free proxy lists or browser cookies.
  - If YouTube blocks the IP (IpBlocked / HTTP 429), stop. Use Apify (cloud), a different network, or wait.

## 7. Don'ts

- Don't rewrite the user's approved text without saying so.
- Don't add sections they removed, such as "how these were picked" or long reasoning.
- Don't invent numbers. Don't call rumours facts.
- Don't push secrets, media or environments. Don't delete anything local without asking.
