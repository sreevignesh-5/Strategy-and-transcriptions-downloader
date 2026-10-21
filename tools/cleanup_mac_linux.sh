#!/usr/bin/env bash
# Frees disk space after transcribing. Push your work to GitHub FIRST.
# Run:  bash tools/cleanup_mac_linux.sh [--delete-models] [--keep-audio]
# Deletes: .venv, .venv-demucs, work/ (audio/vocals), __pycache__.
#   --keep-audio      keep work/audio and work/vocals (and any audio/, vocals/ folders)
#   --delete-models   also delete the downloaded AI models in ~/.cache/huggingface/hub
set -uo pipefail
cd "$(dirname "$0")/.."

DELETE_MODELS=0; KEEP_AUDIO=0
for a in "$@"; do
  case "$a" in
    --delete-models) DELETE_MODELS=1 ;;
    --keep-audio) KEEP_AUDIO=1 ;;
  esac
done

if [ -n "$(git status --porcelain)" ]; then
  echo "WARNING: you have changes not saved to GitHub. Ask Claude to 'save my work to GitHub' first."
  git status --short
  exit 1
fi
git fetch -q origin 2>/dev/null
if [ "$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)" != "0" ]; then
  echo "WARNING: some commits are not pushed yet. Run 'git push' first."
  exit 1
fi

targets=(.venv .venv-demucs)
if [ "$KEEP_AUDIO" = 1 ]; then
  [ -d work ] && find work -mindepth 1 -maxdepth 1 ! -name audio ! -name vocals -exec rm -rf {} +
else
  targets+=(work audio vocals)
fi
for d in "${targets[@]}"; do
  [ -d "$d" ] && { echo "Deleting $d ..."; rm -rf "$d"; }
done
find . -type d -name __pycache__ -prune -exec rm -rf {} +

HUB="$HOME/.cache/huggingface/hub"
for m in models--Systran--faster-whisper-large-v3 models--Systran--faster-whisper-medium models--adefossez--HTDemucs; do
  if [ -d "$HUB/$m" ]; then
    if [ "$DELETE_MODELS" = 1 ]; then echo "Deleting model $m ..."; rm -rf "${HUB:?}/$m"
    else echo "Model kept (use --delete-models to remove): $HUB/$m"; fi
  fi
done
echo "Cleanup done."
