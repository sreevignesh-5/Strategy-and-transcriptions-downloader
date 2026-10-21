#!/usr/bin/env bash
# One-time setup for the transcription tools on Mac or Linux.
# Run:  bash tools/setup_mac_linux.sh
# Creates .venv (Whisper, yt-dlp) and .venv-demucs (music removal) in the repo root.
# Note: Whisper's GPU mode needs an NVIDIA card (Linux). On a Mac it runs on CPU (slower, but it works).
set -euo pipefail
cd "$(dirname "$0")/.."

PY=$(command -v python3 || command -v python)
"$PY" --version

if ! command -v ffmpeg >/dev/null; then
  echo "ffmpeg not found. Mac: brew install ffmpeg   Ubuntu/Debian: sudo apt install ffmpeg"
  exit 1
fi

[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r tools/requirements.txt

[ -d .venv-demucs ] || "$PY" -m venv .venv-demucs
.venv-demucs/bin/python -m pip install --upgrade pip
if command -v nvidia-smi >/dev/null; then
  .venv-demucs/bin/python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
else
  .venv-demucs/bin/python -m pip install torch torchaudio
fi
.venv-demucs/bin/python -m pip install -r tools/requirements-demucs.txt

echo
echo "Setup done. Next: follow tools/README.md. When finished, run: bash tools/cleanup_mac_linux.sh"
