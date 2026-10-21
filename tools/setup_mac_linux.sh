#!/usr/bin/env bash
# One-time setup for the transcription tools on Mac or Linux.
# Run:  bash tools/setup_mac_linux.sh
# Creates .venv (Whisper, yt-dlp, PDF tools) and .venv-demucs (music removal) in the repo root.
# Needs Python 3.14 (tested with 3.14.2; 3.10 to 3.14 are accepted, 3.15 and newer are not yet) and ffmpeg.
# Note: Whisper's GPU mode needs an NVIDIA card (Linux). On a Mac it runs on CPU (slower, but it works).
# If a normal install breaks one day, see "Exact versions" in tools/README.md.
set -euo pipefail
cd "$(dirname "$0")/.."
trap 'echo; echo "SETUP STOPPED (line $LINENO). Show this message to Claude."' ERR

IS_MAC=0
[ "$(uname -s)" = "Darwin" ] && IS_MAC=1

install_hint() {
  if [ "$IS_MAC" = 1 ]; then
    if ! command -v brew >/dev/null 2>&1; then
      echo "  1) Install Homebrew first: open https://brew.sh , copy the one-line command shown there,"
      echo "     paste it into Terminal and press Enter."
      echo "  2) Then run:  brew install ffmpeg python@3.14"
    else
      echo "  Run:  brew install ffmpeg python@3.14"
    fi
  else
    echo "  Ubuntu/Debian:  sudo apt install ffmpeg python3 python3-venv"
    echo "  (If your Linux has no Python 3.10 to 3.14, install Python 3.14 from https://www.python.org/downloads/ )"
  fi
}

echo "Checking Python..."
PY=""
for c in python3.14 python3 python; do
  if command -v "$c" >/dev/null 2>&1 \
     && "$c" -c 'import sys; sys.exit(0 if (3, 10) <= sys.version_info[:2] < (3, 15) else 1)' 2>/dev/null; then
    PY="$c"; break
  fi
done
if [ -z "$PY" ]; then
  echo "No suitable Python found. These tools need Python 3.14 (3.10 to 3.14 work; tested with 3.14.2)."
  echo "The python3 that comes with a Mac is too old, and 3.15 or newer is not supported yet."
  install_hint
  exit 1
fi
echo "Using $("$PY" --version 2>&1) ($PY)"

echo "Checking ffmpeg..."
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg not found."
  install_hint
  exit 1
fi

[ -x .venv/bin/python ] || "$PY" -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r tools/requirements.txt

[ -x .venv-demucs/bin/python ] || "$PY" -m venv .venv-demucs
.venv-demucs/bin/python -m pip install --upgrade pip
if command -v nvidia-smi >/dev/null 2>&1; then
  .venv-demucs/bin/python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
else
  .venv-demucs/bin/python -m pip install torch torchaudio
fi
.venv-demucs/bin/python -m pip install -r tools/requirements-demucs.txt

trap - ERR
echo
echo "Setup done. Next: follow tools/README.md. When finished, run: bash tools/cleanup_mac_linux.sh"
echo "(pip keeps a download cache of a few GB. The cleanup script can empty it with --purge-pip-cache.)"
if [ "$IS_MAC" = 0 ] && command -v nvidia-smi >/dev/null 2>&1; then
  echo "Linux with NVIDIA: before Step 3 of the Tanglish pipeline, set LD_LIBRARY_PATH (see 'Known pitfalls' in tools/README.md)."
fi
