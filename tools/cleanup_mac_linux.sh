#!/usr/bin/env bash
# Frees disk space after transcribing. Push your work to GitHub FIRST.
# Run:  bash tools/cleanup_mac_linux.sh
# Deletes: .venv, .venv-demucs, work/ (audio/vocals), __pycache__.
# Asks before deleting the downloaded AI models in ~/.cache/huggingface/hub.
set -uo pipefail
cd "$(dirname "$0")/.."

if [ -n "$(git status --porcelain)" ]; then
  echo "WARNING: you have changes not pushed to GitHub. Ask Claude to 'save my work to GitHub' first."
  git status --short
  exit 1
fi

for d in .venv .venv-demucs work audio vocals; do
  [ -d "$d" ] && { echo "Deleting $d ..."; rm -rf "$d"; }
done
find . -type d -name __pycache__ -prune -exec rm -rf {} +

HUB="$HOME/.cache/huggingface/hub"
found=()
for m in models--Systran--faster-whisper-large-v3 models--Systran--faster-whisper-medium models--adefossez--HTDemucs; do
  [ -d "$HUB/$m" ] && found+=("$HUB/$m")
done
if [ ${#found[@]} -gt 0 ]; then
  echo "Downloaded AI models found (they re-download automatically next time):"
  printf '  %s\n' "${found[@]}"
  read -r -p "Delete them too? (y/n) " ans
  [ "$ans" = "y" ] && rm -rf "${found[@]}" && echo "Models deleted."
fi
echo "Cleanup done."
