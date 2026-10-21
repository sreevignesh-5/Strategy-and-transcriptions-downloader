#!/usr/bin/env bash
# Frees disk space after transcribing. Your work must be saved on GitHub FIRST.
#
# Run:  bash tools/cleanup_mac_linux.sh [--dry-run] [--delete-models] [--purge-pip-cache] [--delete-audio]
#
# By default it deletes ONLY things that rebuild themselves:
#   .venv, .venv-demucs, __pycache__ folders, and scratch files inside work/
#   (video lists, logs, temporary output).
#
# AUDIO AND VOCALS ARE NEVER DELETED BY DEFAULT (the user's decision, 21 Oct 2026):
#   work/audio, work/vocals, audio/, vocals/ and every audio/video file (.mp3 .m4a .wav .mp4 and similar)
#   are kept. The script only works inside this repo folder, so it never touches anything outside it.
#
# Optional flags. Claude must ask the user and get a clear "yes" BEFORE adding any of them:
#   --delete-audio      also delete work/ completely, plus audio/ and vocals/ (audio files included)
#   --delete-models     also delete the downloaded AI models in ~/.cache/huggingface/hub (about 4.4 GB)
#   --purge-pip-cache   also empty pip's download cache (it was about 4.8 GB on the old laptop)
#   --dry-run           only show what would be deleted; delete nothing
#
# It stops without deleting anything if: git is missing, this is not a git repo, there are
# unsaved changes, GitHub cannot be reached, or some commits are not pushed yet.
# It never asks questions while running, so Claude can run it.
set -uo pipefail
export GIT_TERMINAL_PROMPT=0
cd "$(dirname "$0")/.." || exit 1

DELETE_AUDIO=0; DELETE_MODELS=0; PURGE_PIP=0; DRY=0
for a in "$@"; do
  case "$a" in
    --delete-audio) DELETE_AUDIO=1 ;;
    --delete-models) DELETE_MODELS=1 ;;
    --purge-pip-cache) PURGE_PIP=1 ;;
    --dry-run) DRY=1 ;;
    *) echo "Unknown option: $a"; echo "Options: --dry-run --delete-models --purge-pip-cache --delete-audio"; exit 1 ;;
  esac
done

if [ "$DRY" = 1 ]; then echo "DRY RUN in $(pwd) (nothing will be deleted)"; else echo "Cleanup in $(pwd)"; fi

stop() { echo "STOPPED, nothing was deleted: $1"; exit 1; }

remove() {  # remove <path> <label>
  [ -e "$1" ] || return 0
  if [ "$DRY" = 1 ]; then echo "Would delete ($2): $1"; else echo "Deleting ($2): $1"; rm -rf -- "$1"; fi
}

# 1. Safety check: everything must already be on GitHub.
command -v git >/dev/null 2>&1 || stop "git is not installed, so I cannot check that your work is on GitHub."
[ "$(git rev-parse --is-inside-work-tree 2>/dev/null)" = "true" ] || stop "this folder is not a git repo."
dirty=$(git status --porcelain) || stop "git status failed."
if [ -n "$dirty" ]; then
  echo "These changes are not saved to GitHub:"
  echo "$dirty"
  stop "ask Claude to 'save my work to GitHub' first."
fi
git fetch -q 2>/dev/null || stop "could not reach GitHub or you are not signed in. Ask Claude to run git fetch once, then try again."
upstream=$(git rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>/dev/null) \
  || stop "this branch is not linked to GitHub, so I cannot check that it is pushed."
ahead=$(git rev-list --count '@{u}..HEAD' 2>/dev/null) || stop "could not compare this folder with GitHub."
[ "$ahead" = "0" ] || stop "$ahead commit(s) are not pushed yet. Ask Claude to push them first."
echo "Git check passed: everything is saved on GitHub ($upstream)."

# 2. Optional: pip download cache (done first, while .venv's Python still exists).
if [ "$PURGE_PIP" = 1 ]; then
  PYC=""
  if [ -x .venv/bin/python ]; then PYC=.venv/bin/python
  elif command -v python3 >/dev/null 2>&1; then PYC=python3
  elif command -v python >/dev/null 2>&1; then PYC=python
  fi
  cache_dir=""
  [ -n "$PYC" ] && cache_dir=$("$PYC" -m pip cache dir 2>/dev/null | tail -n 1)
  if [ -n "$cache_dir" ] && [ -d "$cache_dir" ]; then
    size=$(du -sh "$cache_dir" 2>/dev/null | cut -f1)
    if [ "$DRY" = 1 ]; then echo "Would empty the pip download cache ($size): $cache_dir"
    else
      echo "Emptying the pip download cache ($size): $cache_dir"
      "$PYC" -m pip cache purge || echo "pip cache purge failed. You can delete this folder by hand: $cache_dir"
    fi
  else
    echo "pip cache: nothing to empty (or no Python found)."
  fi
fi

# 3. Python environments and __pycache__ folders (they rebuild with tools/setup_mac_linux.sh).
remove .venv "Python environment"
remove .venv-demucs "Python environment"
while IFS= read -r -d '' p; do
  remove "$p" "__pycache__"
done < <(find . \( -path ./.git -o -path ./.venv -o -path ./.venv-demucs \) -prune -o -type d -name __pycache__ -prune -print0)

# 4. work/ scratch. Audio is touched only when --delete-audio was given.
is_media() {
  local ext="${1##*.}"
  ext=$(printf '%s' "$ext" | tr '[:upper:]' '[:lower:]')
  case "$ext" in
    mp3|m4a|wav|mp4|webm|mkv|mov|opus|ogg|flac|aac|wma|aiff|aif|avi|m4v|flv|3gp|mpg|mpeg|ts|mts|wmv|mka|m4b|amr|caf) return 0 ;;
    *) return 1 ;;
  esac
}
if [ "$DELETE_AUDIO" = 1 ]; then
  for d in work audio vocals; do remove "$d" "folder with audio, --delete-audio was given"; done
else
  for d in work/audio work/vocals audio vocals; do
    [ -d "$d" ] && echo "Kept $d (audio is never deleted without --delete-audio)"
  done
  if [ -d work ]; then
    kept=0
    while IFS= read -r -d '' f; do
      if is_media "$f"; then kept=$((kept + 1)); continue; fi
      remove "$f" "scratch file in work"
    done < <(find work \( -path work/audio -o -path work/vocals \) -prune -o -type f -print0)
    if [ "$DRY" != 1 ]; then
      # remove empty folders left behind (rmdir only removes empty ones)
      while IFS= read -r -d '' d; do
        case "$d" in work/audio|work/audio/*|work/vocals|work/vocals/*) continue ;; esac
        rmdir "$d" 2>/dev/null || true
      done < <(find work -mindepth 1 -depth -type d -print0)
    fi
    [ "$kept" -gt 0 ] && echo "Kept $kept audio/video file(s) inside work/ (never deleted without --delete-audio)."
  fi
fi

# 5. Downloaded AI models: kept unless --delete-models was given.
HUB="$HOME/.cache/huggingface/hub"
for m in models--Systran--faster-whisper-large-v3 models--Systran--faster-whisper-medium models--adefossez--HTDemucs; do
  if [ -d "$HUB/$m" ]; then
    if [ "$DELETE_MODELS" = 1 ]; then remove "${HUB:?}/$m" "AI model, --delete-models was given"
    else echo "AI model kept (deleted only with --delete-models, after the user says yes): $HUB/$m"; fi
  fi
done

if [ "$DRY" = 1 ]; then
  echo "Dry run finished. Nothing was deleted."
else
  echo "Cleanup done. Audio and vocals were kept unless --delete-audio was given."
fi
