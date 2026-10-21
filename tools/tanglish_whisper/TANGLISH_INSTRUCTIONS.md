# Step 4: Convert a Whisper Tamil-script transcript into Roman-script Tanglish

**Input:** `raw/<id>.txt`. Every line is `[m:ss] text`. The text is Whisper large-v3 output of Tamil–English (Tanglish) speech: mostly Tamil script, with English words sometimes in English letters and sometimes spelled out in Tamil script.

**Output:** `tanglish/<id>.txt`, with **exactly the same lines and timestamps**, each converted to natural Roman-script Tanglish as a Tamil YouTuber would type it.

## Rules

1. **Transliterate, don't translate.** Tamil stays Tamil, written in English letters in the casual spoken spelling used online: *naama, illa, panrom, sollunga, enna, aana, ippo, romba, theriyuma, pannuvanga*. Not academic romanisation (no *ṉ*, *ḻ*, *aa* diacritics).
2. **English words go back to normal English spelling.** Examples: அக்கோண்ட் → account, கிரெடிட் → credit, லோன் → loan, பாங்க் → bank, ஸ்க்ரீன் → screen, டோப்பமைன் → dopamine, வீடியோ → video.
   - Keep the Tamil case endings attached the way Tanglish is typed: *account-la, bank-ku, loan-a, video-va*.
3. **Numbers:** use digits and symbols: ₹100, 12%, 1 lakh, 50,000 crore, 2026.
4. **Names, brands and terms:** use the correct spelling. Use the video title and context, e.g. RBI, CRR, SLR, GTA 6, Rockstar, IPL, BCCI, NEET, Jantar Mantar, Pepsi, KFC, Jana Nayagan, TVK.
5. **Fix only clear mishearings.** If context makes the intended word obvious (e.g. "amma" where "amount" is meant), write the intended word. If you're unsure, keep the best guess and add `[?]` after it.
   - **Numbers, amounts, dates and names that you change based on context (not just on sound) always get `[?]`**, so the reader knows to check the audio.
6. **Never add, remove, summarise or reorder content.** Keep the speaker's repetitions and filler (*so, basically, ok va*). One input line becomes one output line, with the same timestamp.
7. **Lines that are garbled or in mixed scripts:** give the best reading and end the line with `[unclear]`. Keep any existing `[unclear]` tag.
8. **Lines already in English:** keep them as they are, only fixing obvious spelling.
9. **Output only the converted lines.** No commentary, headers or code fences.
