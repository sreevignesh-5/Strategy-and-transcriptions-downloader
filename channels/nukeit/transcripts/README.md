# NukeIt transcripts

## Long-form videos (YouTube @NukeIt_Official)

Every talking long-form video is covered. The brand quiz is a game format, so it has no transcript.

| Video ID | Title | Tanglish transcript | Raw Whisper (Tamil script) |
|---|---|---|---|
| AWpD714clhI | The Truth About Banks Nobody Explains | `longform_tanglish/AWpD714clhI.txt` | yes |
| 3WdBlJcdeSo | The Genius Business Strategy Behind GTA 6 | `longform_tanglish/3WdBlJcdeSo.txt` | yes |
| dll7jEI4cBA | What Happens When Rich & Poor Kids Studied Together? | `longform_tanglish/dll7jEI4cBA.txt` | yes |
| 7wi1If5Xz1g | Why Are Students Protesting at Jantar Mantar? (NEET) | `longform_tanglish/7wi1If5Xz1g.txt` | yes |
| 0mmOUEluVG4 | Can Jana Nayagan REALLY Cross ₹1,000 Crore? | `longform_tanglish/0mmOUEluVG4.txt` | yes (song lyrics from 6:37 removed) |
| 0zqJ-rUnI4A | India's Secret Gold Move | `longform_tanglish/0zqJ-rUnI4A.txt` and Gemini `gemini-code-1792502090773.txt` | yes |
| twjVzCNhnME | IPL Is NOT Cricket, It's a ₹50,000 Crore Business Empire | `longform_tanglish/twjVzCNhnME.txt` | yes |
| KS7AELgcSwA | Who Really Runs India? From Councillor to PM | Gemini `gemini-code-1792501923456.txt` | yes |
| wcAjXgILKyU | Don't Buy Land Until You Know This One Thing | Gemini `gemini-code-1792501277732.txt` | no |
| 13BPK6LvtBs | This Chocolate Was BANNED in the US but Loved in India! (Kinder Joy) | Gemini `gemini-code-1792500908138.txt` | no |
| EsR0MeKh0mU | They're STEALING Your Food! (Shrinkflation, Boomer) | Gemini `gemini-code-1792500754582.txt` | no |
| Va2KQnDwaHc | This One Family Controls Pepsi, KFC, Pizza Hut & More! | Gemini `gemini-code-1792500441604.txt` | no |
| Y2C-jaKBiFU | Only 1% Can Guess All These Brands! (quiz) | none (game format) | no |

The Gemini files live in `longform_tanglish/Nuke by me transcripts/`. They came from another tool, are in SRT format, and contain `[cite: N]` markers that you can ignore.

**Legend:**
- `[unclear]`: hard to hear.
- `[?]`: a best guess; check the audio before quoting it.
- Timestamps are `[minutes:seconds]`.

## Known issues (read before quoting a line)

These come from the Tanglish conversion reports in chat 2 (20 Oct 2026; see `../../archive/conversation_readable.md`). Whisper sometimes **translated** Tamil speech into English, or English into formal Tamil. Those lines are Whisper's words, not the host's words, so never quote them as the host's.

**0zqJ-rUnI4A (India's Secret Gold Move)**
- Prefer the Gemini copy: `longform_tanglish/Nuke by me transcripts/gemini-code-1792502090773.txt`. In chat 2 Claude judged it cleaner and used it.
- Our Whisper copy has machine-translated English at 5:53 to 6:18 (12 lines, for example "Because, their total gold is 880 tons.") and probably at 1:46 ("tariff's percentage is 18% reduced").
- Tariff lines 1:28 to 1:38 say 26% + 25% = 51%. The widely reported total was 50% (see the playbook's Appendix C). Check the audio before using this number.

**0mmOUEluVG4 (Jana Nayagan)**
- Ticket price "₹160 [?]" (3 lines, 2:16 to 2:33): Whisper wrote "120". ₹160 was inferred from the speaker's own maths (₹24 of 18% GST plus ₹136 net). Check the audio before quoting it.
- Translated by Whisper: 1:10 to 1:16 (a news clip), and around 1:19 to 1:45 and 4:44 to 4:58 (English words turned into formal Tamil, mostly tagged `[unclear]`).
- Song lyrics from 6:37 to the end are replaced with `[song lyrics - not transcribed]` (6:37, 6:41, 6:49, 6:54), in both this copy and the Tamil-script copy. The converter first kept 6:41 as a spoken line; on 21 Oct 2026 it was replaced to match the Tamil-script copy. Lyrics are never written out in this repo.

**AWpD714clhI (The Truth About Banks)**
- At 6:53 the speaker says "Unity Finance Bank". The real name is Unity Small Finance Bank. The transcript keeps what he said.

**7wi1If5Xz1g (NEET / Jantar Mantar)**
- "MCAT [?]" (1:35) and "UCAT [?]" (1:49) are guesses. Whisper wrote "MC 18" and "UC18".
- "14.44" (1:12) has no % sign, because the transcript doesn't say whether it is a percentage.

**KS7AELgcSwA (Who Really Runs India?)**
- We only have the raw Whisper copy in Tamil script. For Tanglish, use the Gemini copy `gemini-code-1792501923456.txt`.

## Reels (Instagram @nuke.it._)

- `reels_68_tanglish.txt`: all 68 reels ranked by views, with views, likes, comments and length, plus the full Tanglish transcript of each. It's the text of `../source_files/nuke.it._ - ALL 68 reels by views Tanglish.pdf`.
- Per-reel numbers in machine-readable form: `../data/reel_stats.json`.
