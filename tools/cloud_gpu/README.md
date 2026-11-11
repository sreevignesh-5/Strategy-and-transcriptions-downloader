# Transcribe on a rented cloud GPU (for computers without an NVIDIA card)

Use this when the only computer available has an AMD graphics card. On Windows, our tools can't use AMD cards and fall back to the processor, which is about 10x slower.

**Budget rule (the user's limit):** under $5 per run. A run like Epaphra (57 videos, about 15 hours of audio) costs about **$0.50 to $1.50**.

## The plan in one picture

1. **Your PC** (any PC, AMD is fine): download the audio. YouTube often blocks cloud servers, so download from home.
2. **Cloud GPU** (RunPod RTX 4090): music removal and Whisper transcription, about 30 to 45 minutes.
3. **Back on your PC** (Claude): convert to Tanglish and push to GitHub.

## Option A: RunPod (fast, paid, capped)

1. **Make an account** at runpod.io. You do this yourself; Claude can't create accounts or add payments.
2. **Cap your spending:** Billing, then add **$5 prepaid credit**. Keep **auto-pay / auto-recharge OFF**, so you can never spend more than that $5.
3. **Get the audio on your PC.** Ask Claude: "Download the audio for channel <name> into work/<name>/audio and zip it." Claude uses yt-dlp with slow pacing.
4. **Start the GPU:**
   - Go to Pods, then Deploy.
   - Pick **RTX 4090** (Community Cloud, about $0.35 to $0.70 per hour). An RTX 3090 or A5000 is fine too, and cheaper.
   - Template: **RunPod PyTorch**. Disk: 30 GB is enough.
   - Click Deploy, then **Connect, then Jupyter Lab**.
5. **Upload:**
   - In Jupyter, open a Terminal and run `git clone <repo address> repo`. To get the address, run `git remote get-url origin` in your own copy of the repo. On 11 Nov 2026 it was https://github.com/sreevignesh5/Strategy-and-transcriptions-downloader.
   - The repo is private, so GitHub asks you to sign in. Use a personal access token you create on GitHub (Settings, then Developer settings, then Fine-grained token, read and write access to this one repo). You type it yourself; never paste it into a chat.
   - Drag your audio zip into Jupyter, then run `cd repo && mkdir -p work/<name> && unzip ../audio.zip -d work/<name>/`.
6. **Run:** `bash tools/cloud_gpu/run_cloud.sh <name>` (normal mode; batched mode lost words on Tamil in testing). On an RTX 4090, 15 hours of audio takes about 1.5 to 2 hours.
7. **Save the result:** either `git add channels/<name>/transcripts && git commit -m "Raw transcripts" && git push`, or download `work/<name>/results.zip` from Jupyter.
8. **TERMINATE the pod** (the trash-can icon). **Stop is not enough:** a stopped pod still charges for its disk. Check that Billing shows no running pods.

**Rough cost math:** setup about 10 minutes, plus GPU work about 30 to 45 minutes, so about 1 hour times $0.35 to $0.70, which comes to about **$0.50 to $1.50**. Even a slow 3-hour run on a 4090 stays under $2.50.

## Option B: Google Colab (free, slower)

- Free T4 GPU, about as fast as an RTX 4050 laptop. Good as a free backup, or to split the videos with another machine.
- Sessions can disconnect after a few hours or when idle, so run 15 to 20 videos per session.
- Steps:
  1. colab.research.google.com, then New notebook.
  2. Runtime, then Change runtime type, then **T4 GPU**.
  3. Upload the audio zip with the Files panel.
  4. In a cell: `!git clone <repo address> repo` (the same address as in Option A; sign in as above).
  5. Then: `!cd repo && mkdir -p work/<name> && unzip -q /content/audio.zip -d work/<name>/ && bash tools/cloud_gpu/run_cloud.sh <name>`
  6. Download `repo/work/<name>/results.zip`.
- Don't pay for Colab Pro just for this. At $10 a month it is over the per-run budget; RunPod is cheaper for one-off runs.

## After the cloud run (on any PC, no GPU needed)

Ask Claude: "Convert the new raw transcripts in channels/<name>/transcripts/longform_tamil_script_whisper/ to Tanglish using tools/tanglish_whisper/TANGLISH_INSTRUCTIONS.md, then push."

## Status

- Written on 23 Oct 2026. The pipeline itself is tested on an RTX 4050 (Windows).
- This cloud script has not run on RunPod or Colab yet. On the first run, try 2 videos first (keep only 2 rows in `work/<name>/videos.tsv`), then run the rest.
