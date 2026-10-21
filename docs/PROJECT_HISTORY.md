# Project history: what we did, why, and what's next

Everything here happened in October 2026 with Claude Code (desktop app). The full chat is saved in `archive/`:
- `conversation_readable.md`: the readable copy, 206 messages;
- `session-export-2026-10-21.zip`: the raw export.

## Why this work exists

- The user researches topics and writes scripts for **NukeIt**, a Tamil business and money explainer channel, and pitches them to NukeIt's founder.
- To do that well we needed:
  1. the channel's own transcripts and numbers;
  2. a decoded "how NukeIt writes" playbook;
  3. fresh, fact-checked topics;
  4. finished scripts.
- Think School came first. It's the gold standard for Indian business case studies, so we studied how they research and structure episodes.

## Timeline

### Phase 1: Think School (earlier chat, before the fork)

1. **Bulk transcripts.** The user asked for 200 videos using a GitHub tool they found (`roundyyy/yt-bulk-subtitles-downloader`), used "safely".
   - We built our own safer tool instead: `tools/youtube_captions/yt_transcripts.py`.
   - **Decision:** try the methods in order (Apify cloud, then local API, then yt-dlp), and stop on IP blocks. No proxies, no cookies.
   - YouTube blocked the local IP (IpBlocked/429), so the cloud method (Apify) did the bulk of the work.
2. **Scope changed:** the latest 200 *solo case studies*, 10-40 minutes, no podcasts. The result is 199 transcripts (#164 is age-restricted).
3. **Analysis:**
   - Ten parallel readers took 20 transcripts each, then the notes were merged.
   - The output is `thinkschool/ThinkSchool_Analysis_and_Findings.md` and `findings.md`.
4. **Claude Project files:** the transcripts and findings were packed into 1-2 files ("just pile up, don't research again"). They're in `thinkschool/extra_versions/`.
5. **Runbook for a senior:** `tools/youtube_captions/YouTube_Transcript_Runbook.md`, so anyone can re-run the download from Claude Code.
6. **Instagram reel transcript** (`DeLw2M6mx8n`): this was done, then lost. **It has not been redone.**

### Phase 2: NukeIt (this chat, after the fork)

7. **Rebuilt the lost files** (runbook, script) in `Desktop\Transcription download`.
8. **NukeIt long-form transcripts.** YouTube has no Tamil captions for these videos, so we built the Tanglish Whisper pipeline (`tools/tanglish_whisper/`):
   - Demucs removes the music.
   - Whisper large-v3 transcribes the Tamil.
   - Loop repair and gap fill catch Whisper's failures.
   - Claude then converts the text to Tanglish.
   - **Key lessons:** English hints make Whisper translate; Whisper's default thresholds drop Tamil speech.

   The user stopped it after 6-7 videos because they already had 6 transcripts from Gemini. Together these cover all 12 talking videos (see `nukeit/transcripts/README.md`).
9. **Long-form topic brief.** We analysed all 12 transcripts plus the stats, then went through many revisions with the user. The **final 6, in the user's order**:
   1. Sun TV: one family owns Jailer 2 & 3 cricket teams.
   2. CSK without Dhoni: No.1 brand to No.4.
   3. Campa Cola vs Coke & Pepsi (and Bovonto), with Ajith Kumar promoting Campa.
   4. Who pays for your Diwali sale discount?
   5. MRF: from a balloon shed to a ₹1.2 lakh share.
   6. Arun Ice Cream vs Aavin: the Hatsun story.
   - Page: `nukeit/briefs/nukeit_topic_brief.html`, published at https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR.
   - **User decisions:**
     - Drop "Diwali omni bus", because the founder had used it as an example.
     - Use exact NukeIt title templates.
     - Openings in NukeIt's exact line-by-line style (the user wrote some themselves).
     - No emojis or images in the money map.
     - No em dashes.
     - "We" voice.
10. **Reels topic brief** (a NEW page, separate from long-form). We studied all 68 reels, then picked 6 fresh topics:
    1. Who really owns Anirudh's hit songs? (Sun/Kaviya Maran wedding hook)
    2. Why Zoho gave no hike this year.
    3. The "wastage" line on your jewellery bill.
    4. Where your Tirupati hair goes.
    5. Pink tax: real or myth?
    6. One wedding = 2x a child's education.
    - Page: `nukeit/briefs/nukeit_reels_brief.html`, published at https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA.
    - Research and fact-checks: `nukeit/research/`.
    - **Verified examples:**
      - The UPI fee news was confirmed through the Finance Ministry FAQ.
      - The reception on 21 Nov 2026 in Chennai was reported via the Telangana CMO. The couple had not personally confirmed it, and the Greece ceremony is unverified.
11. **Scripting decode.** A line-by-line study of 68 reels and 12 long-form scripts produced `nukeit/playbook/nukeit_scripting_playbook.md` (10.6K words). It covers:
    - the formula and hook library;
    - curiosity knots and payoffs;
    - the CTA library and common fails;
    - 15 enhancement rules and a 24-point checklist.

    It's also saved as Claude memory (`docs/claude_memory/`).
12. **Reel 1 script (Anirudh/Hukum):**
    - Many rounds: add layers, make it crisp, the user's own rewrite, "what's missing vs NukeIt", fix all.
    - **The user's final version** became a PDF: headings only, no colour highlight, speaker "Prabha" not "Host".
    - Files: `nukeit/scripts/reels/Reel1_Anirudh_Hukum_Script.pdf` and `.md`.
13. **Reel 2 script (Zoho):**
    - The user asked for a technical word to keep viewers watching to the end, so the reveal became "Inference!".
    - It's a draft and not yet approved: `nukeit/scripts/reels/Reel2_Zoho_Inference_Script.md`.
14. **GitHub push (21 Oct 2026).** Everything was organised into this repo, with guides for a new device or account, so the local copies can be deleted to free space.

## Decisions to keep

| Decision | Reason |
|---|---|
| No free proxies, no browser cookies, stop on IP block | Safety: protects the user's accounts and IP |
| Whisper with no prompt or hotwords, ratio 2.8, no_speech off | Tamil-specific; tested on real NukeIt audio |
| "We" voice, short points, no dashes, no emojis | The user's repeated corrections |
| Every number sourced and dated | The work goes to the founder; it must be defensible |
| New page for each deliverable type | The user asked for it explicitly |
| Song lyrics removed from the Jana Nayagan raw transcript (from 6:37) | Copyright |

## What's next

See [`MASTER_GUIDE.md` Part 10](MASTER_GUIDE.md#part-10-whats-next-open-tasks). In short:
1. Review and finish the Reel 2 (Zoho) script.
2. Write scripts for reels 3-6.
3. Expand the long-form picks into full scripts.
4. Re-check fast-moving facts before shooting.
