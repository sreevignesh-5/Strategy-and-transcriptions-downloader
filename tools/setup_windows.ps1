# One-time setup for the transcription tools on Windows.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1
# Creates .venv (Whisper, yt-dlp) and .venv-demucs (music removal) in the repo root.
# Needs about 7 GB of disk for the environments; the models (about 4.4 GB) download on first run.

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

Write-Host "Checking Python..."
if ($null -eq (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python not found. Install Python 3.10+ from https://www.python.org/downloads/ (tick 'Add python.exe to PATH'), or run: winget install Python.Python.3.12"
    Write-Host "Then close and reopen the terminal (or the Claude app) and run this script again."
    exit 1
}
python --version

Write-Host "Checking ffmpeg..."
$ff = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($null -eq $ff) {
    Write-Host "ffmpeg not found. Installing with winget..."
    winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
    Write-Host "ffmpeg installed. Close and reopen the terminal (or the Claude app) so it is found, then run this script again."
    exit 0
}

$gpu = $null -ne (Get-Command nvidia-smi -ErrorAction SilentlyContinue)
Write-Host ("NVIDIA GPU detected: " + $gpu)

if (-not (Test-Path ".venv")) { python -m venv .venv }
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -r tools\requirements.txt

if (-not (Test-Path ".venv-demucs")) { python -m venv .venv-demucs }
.\.venv-demucs\Scripts\python -m pip install --upgrade pip
if ($gpu) {
    .\.venv-demucs\Scripts\python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
} else {
    .\.venv-demucs\Scripts\python -m pip install torch torchaudio
}
.\.venv-demucs\Scripts\python -m pip install -r tools\requirements-demucs.txt

Write-Host ""
Write-Host "Setup done. Next: follow tools\README.md. When finished, run tools\cleanup_windows.ps1 to free space."
