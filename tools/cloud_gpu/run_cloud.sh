#!/usr/bin/env bash
# Run the Tanglish pipeline (Demucs + Whisper large-v3, batched) on a rented Linux NVIDIA GPU
# (RunPod "PyTorch" template, or Google Colab with a GPU runtime).
#
# Usage (inside the cloud machine, from the repo folder):
#   bash tools/cloud_gpu/run_cloud.sh <channel> [batch_size]
# Example:
#   bash tools/cloud_gpu/run_cloud.sh epaphraa
#
# Expects:
#   work/<channel>/audio/*.m4a|*.mp3|*.webm   audio you uploaded (download it on your own PC: YouTube often blocks cloud IPs)
#   work/<channel>/videos.tsv                 id <TAB> seconds <TAB> title (e.g. copy channels/<channel>/data/selected_videos.tsv)
# Writes:
#   channels/<channel>/transcripts/longform_tamil_script_whisper/<id>.json + .txt
#   work/<channel>/results.zip                the same files zipped, to download if you don't push from the cloud
set -euo pipefail
cd "$(dirname "$0")/../.."
CH="${1:?channel name, e.g. epaphraa}"
BATCH="${2:-0}"   # 0 = normal mode (recommended; batched mode lost words on Tamil in testing)
W="work/$CH"
OUT="channels/$CH/transcripts/longform_tamil_script_whisper"
[ -d "$W/audio" ] || { echo "Put the audio in $W/audio first"; exit 1; }
[ -f "$W/videos.tsv" ] || cp "channels/$CH/data/selected_videos.tsv" "$W/videos.tsv"

echo "== 1/4 System packages"
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg >/dev/null; }
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

echo "== 2/4 Python packages (one environment is enough on Linux)"
python3 -m pip install -q --upgrade pip
python3 -m pip install -q "faster-whisper==1.2.1" "av>=14,<16" "nvidia-cublas-cu12" "nvidia-cudnn-cu12>=9,<10" demucs soundfile
python3 -c "import torch; assert torch.cuda.is_available(), 'No GPU visible'; print('torch', torch.__version__)" \
  || python3 -m pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cu128
# Let CTranslate2 (faster-whisper) find the pip-installed CUDA libraries
NV=$(python3 -c "import nvidia, os; print(os.path.dirname(nvidia.__path__[0]))" 2>/dev/null || true)
[ -n "$NV" ] && export LD_LIBRARY_PATH="$NV/nvidia/cublas/lib:$NV/nvidia/cudnn/lib:${LD_LIBRARY_PATH:-}"

echo "== 3/4 Remove background music (Demucs)"
python3 tools/tanglish_whisper/separate_vocals.py "$W/audio" "$W/vocals"

echo "== 4/4 Transcribe (Whisper large-v3, batch $BATCH)"
WHISPER_BATCH="$BATCH" python3 tools/tanglish_whisper/transcribe_tamil.py "$W/vocals" "$W/videos.tsv" "$OUT"

python3 -m zipfile -c "$W/results.zip" "$OUT"
echo "Done. Transcripts: $OUT  (zip: $W/results.zip)"
echo "Next: push to GitHub (git add/commit/push) or download results.zip, then TERMINATE the pod."
