# Step 4: Convert a Whisper Tamil-script transcript into Roman-script Tanglish

**Input:** `raw/<id>.txt`. Every line is `[m:ss] text`. The text is Whisper large-v3 output of Tamil-English (Tanglish) speech: mostly Tamil script, with English words sometimes in English letters and sometimes spelled out in Tamil script.

**Output:** `tanglish/<id>.txt`, with **exactly the same lines and timestamps**, each converted to natural Roman-script Tanglish as a Tamil YouTuber would type it.

## Rules

1. **Transliterate, don't translate.** Tamil stays Tamil, written in English letters in the casual spoken spelling used online: *naama, illa, panrom, sollunga, enna, aana, ippo, romba, theriyuma, pannuvanga*. Not academic romanisation (no *ṉ*, *ḻ*, *aa* diacritics).
2. **English words go back to normal English spelling.** Examples: அக்கோண்ட் → account, கிரெடிட் → credit, லோன் → loan, பாங்க் → bank, ஸ்க்ரீன் → screen, டோப்பமைன் → dopamine, வீடியோ → video.
   - Keep the Tamil case endings attached the way Tanglish is typed: *account-la, bank-ku, loan-a, video-va*.
3. **Numbers:** use digits and symbols: ₹100, 12%, 1 lakh, 50,000 crore, 2026.
4. **Names, brands and terms:** use the correct spelling. Use the video title and context, e.g. RBI, CRR, SLR, GTA 6, Rockstar, IPL, BCCI, NEET, Jantar Mantar, Pepsi, KFC, Jana Nayagan, TVK.
5. **Fix only clear mishearings.** If context makes the intended word obvious (e.g. "amma" where "amount" is meant), write the intended word. If you're unsure, keep the best guess and add `[?]` after it.
   - **Numbers, amounts, dates and names that you change based on context (not just on sound) always get `[?]`**, so the reader knows to check the audio.
6. **Never add, remove, summarise or reorder content.** Keep the speaker's repetitions and filler (*so, basically, ok va*). One input line becomes one output line, with the same timestamp. The only exception is song lyrics (rule 10).
7. **Lines that are garbled or in mixed scripts:** give the best reading and end the line with `[unclear]`. Keep any existing `[unclear]` tag.
8. **Lines already in English:** keep them as they are, only fixing obvious spelling.
9. **Output only the converted lines.** No commentary, headers or code fences.
10. **Song lyrics (copyright):** never write out sung lyrics, in any script. Replace each sung-lyric line with `[song lyrics - not transcribed]` and keep its timestamp. Keep any spoken line between songs. This is the only exception to rule 6. (In Oct 2026 this was done for 0mmOUEluVG4 from 6:37.)

## Check before saving

Do these 4 checks on every converted file. A file that fails (a), (b) or (c) is not finished.

- **(a) Same number of lines** as the raw input file.
- **(b) Same timestamps:** every line starts with the same `[m:ss]` as the raw line in the same position.
- **(c) No Tamil script left:** no characters from U+0B80 to U+0BFF.
- **(d) Report to the user** (in the chat, not inside the file):
  - how many lines have `[unclear]` and how many have `[?]`;
  - how many lines are `[song lyrics - not transcribed]`;
  - any lines you think Whisper translated into English (stilted, full-sentence English where the speaker was talking Tamil). Those are not the speaker's own words, so they should not be quoted as such.

The script `tools/tanglish_whisper/check_tanglish.py` runs (a) to (c) and prints the counts for (d):

```bash
.venv/Scripts/python tools/tanglish_whisper/check_tanglish.py channels/nukeit/transcripts/longform_tamil_script_whisper channels/nukeit/transcripts/longform_tanglish <id>
```
