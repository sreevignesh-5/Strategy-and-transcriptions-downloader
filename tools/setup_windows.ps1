# One-time setup for the transcription tools on Windows.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1
# Creates .venv (Whisper, yt-dlp, PDF tools) and .venv-demucs (music removal) in the repo root.
# Needs Python 3.14 (tested with 3.14.2; 3.10 to 3.14 are accepted, 3.15 and newer are not yet).
# Needs about 7 GB of disk for the environments; the AI models (about 4.4 GB) download on first use.
# If a normal install breaks one day, see "Exact versions" in tools\README.md (the lock files).

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

function Invoke-Step {
    # Runs a program and stops the setup if it fails.
    # (Windows PowerShell does not stop by itself when a program like pip fails.)
    param([string]$Exe, [string[]]$Arguments)
    Write-Host ">> $Exe $($Arguments -join ' ')"
    # pip prints notices on stderr; judge success only by the exit code.
    $ErrorActionPreference = "Continue"
    & $Exe @Arguments
    $code = $LASTEXITCODE
    if ($code -ne 0) { throw "This step failed (exit code $code): $Exe $($Arguments -join ' ')" }
}

function Get-PythonVersion {
    # Returns "3.14" style text, or $null if this Python does not run.
    param([string]$Exe, [string[]]$Prefix)
    try {
        $out = & $Exe @Prefix -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>$null
        if ($LASTEXITCODE -eq 0 -and $out) { return ("$($out | Select-Object -Last 1)").Trim() }
    } catch { }
    return $null
}

Write-Host "Checking Python..."
$PyExe = $null; $PyPre = @(); $PyVer = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
    # The Python launcher / install manager: prefer the tested version 3.14.
    $v = Get-PythonVersion "py" @("-3.14")
    if ($v) { $PyExe = "py"; $PyPre = @("-3.14"); $PyVer = $v }
}
if (-not $PyExe -and (Get-Command python -ErrorAction SilentlyContinue)) {
    $v = Get-PythonVersion "python" @()
    if ($v) { $PyExe = "python"; $PyPre = @(); $PyVer = $v }
}
if (-not $PyExe) {
    Write-Host "Python 3.14 was not found."
    Write-Host "Install it: open https://www.python.org/downloads/ , install the 'Python install manager', then run:  py install 3.14"
    Write-Host "(Another way: winget install Python.Python.3.14)"
    Write-Host "Then close and reopen the terminal (or the Claude app) and run this script again."
    exit 1
}
if ([version]$PyVer -lt [version]"3.10" -or [version]$PyVer -ge [version]"3.15") {
    Write-Host "Found Python $PyVer, but these tools need Python 3.14 (3.10 to 3.14 work; tested with 3.14.2)."
    Write-Host "Python 3.15 and newer are not supported yet, because some packages have no ready-made build for them."
    Write-Host "Install 3.14 with:  py install 3.14   (or winget install Python.Python.3.14), then run this script again."
    exit 1
}
Write-Host "Using Python $PyVer ($PyExe $($PyPre -join ' '))"
if ($PyVer -ne "3.14") { Write-Host "Note: the tools were tested with Python 3.14. $PyVer should work, but 3.14 is safest." }

Write-Host "Checking ffmpeg..."
if ($null -eq (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "ffmpeg not found. Installing with winget..."
    if ($null -eq (Get-Command winget -ErrorAction SilentlyContinue)) {
        Write-Host "winget is not available. Install ffmpeg by hand (https://ffmpeg.org/download.html), add it to PATH, then run this script again."
        exit 1
    }
    winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
    if ($LASTEXITCODE -ne 0) { Write-Host "The ffmpeg install did not finish (exit code $LASTEXITCODE). Show this message to Claude."; exit 1 }
    Write-Host "ffmpeg installed. Close and reopen the terminal (or the Claude app) so it is found, then run this script again."
    exit 0
}

$gpu = $null -ne (Get-Command nvidia-smi -ErrorAction SilentlyContinue)
Write-Host ("NVIDIA GPU detected: " + $gpu)

try {
    if (-not (Test-Path -LiteralPath ".venv\Scripts\python.exe")) { Invoke-Step $PyExe ($PyPre + @("-m", "venv", ".venv")) }
    Invoke-Step ".\.venv\Scripts\python.exe" @("-m", "pip", "install", "--upgrade", "pip")
    Invoke-Step ".\.venv\Scripts\python.exe" @("-m", "pip", "install", "-r", "tools\requirements.txt")

    if (-not (Test-Path -LiteralPath ".venv-demucs\Scripts\python.exe")) { Invoke-Step $PyExe ($PyPre + @("-m", "venv", ".venv-demucs")) }
    Invoke-Step ".\.venv-demucs\Scripts\python.exe" @("-m", "pip", "install", "--upgrade", "pip")
    if ($gpu) {
        Invoke-Step ".\.venv-demucs\Scripts\python.exe" @("-m", "pip", "install", "torch", "torchaudio", "--index-url", "https://download.pytorch.org/whl/cu128")
    } else {
        Invoke-Step ".\.venv-demucs\Scripts\python.exe" @("-m", "pip", "install", "torch", "torchaudio")
    }
    Invoke-Step ".\.venv-demucs\Scripts\python.exe" @("-m", "pip", "install", "-r", "tools\requirements-demucs.txt")
} catch {
    Write-Host ""
    Write-Host "SETUP STOPPED: $($_.Exception.Message)"
    Write-Host "Show this message to Claude. If a package version is the problem, see 'Exact versions' in tools\README.md."
    exit 1
}

Write-Host ""
Write-Host "Setup done. Next: follow tools\README.md. When finished, run tools\cleanup_windows.ps1 to free space."
Write-Host "(pip keeps a download cache of a few GB. The cleanup script can empty it with -PurgePipCache.)"
