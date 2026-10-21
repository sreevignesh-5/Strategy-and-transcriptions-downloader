# Frees disk space after transcribing. Your work must be saved on GitHub FIRST.
#
# Run:  powershell -ExecutionPolicy Bypass -File tools\cleanup_windows.ps1 [-DryRun] [-DeleteModels] [-PurgePipCache] [-DeleteAudio]
#
# By default it deletes ONLY things that rebuild themselves:
#   .venv (about 2.4 GB), .venv-demucs (about 4.4 GB), __pycache__ folders,
#   and scratch files inside work\ (video lists, logs, temporary output).
#
# AUDIO AND VOCALS ARE NEVER DELETED BY DEFAULT (the user's decision, 21 Oct 2026):
#   work\audio, work\vocals, audio\, vocals\ and every audio/video file (.mp3 .m4a .wav .mp4 and similar)
#   are kept. The script only works inside this repo folder, so it never touches anything outside it,
#   such as Desktop\Transcription download\audio, \vocals or Downloads\Nuke assets\auidos.
#
# Optional switches. Claude must ask the user and get a clear "yes" BEFORE adding any of them:
#   -DeleteAudio     also delete work\ completely, plus audio\ and vocals\ (audio files included)
#   -DeleteModels    also delete the downloaded AI models (about 4.4 GB in your user folder)
#   -PurgePipCache   also empty pip's download cache (it was about 4.8 GB on the old laptop)
#   -DryRun          only show what would be deleted; delete nothing
#
# It stops without deleting anything if: git is missing, this is not a git repo, there are
# unsaved changes, GitHub cannot be reached, or some commits are not pushed yet.
# It never asks questions while running, so Claude can run it.
param(
    [switch]$DeleteAudio,
    [switch]$DeleteModels,
    [switch]$PurgePipCache,
    [switch]$DryRun
)

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
if ($DryRun) { Write-Host "DRY RUN in $root (nothing will be deleted)" } else { Write-Host "Cleanup in $root" }

function Stop-Cleanup([string]$Message) {
    Write-Host "STOPPED, nothing was deleted: $Message"
    exit 1
}

function Remove-Target([string]$Path, [string]$Label) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    if ($DryRun) { Write-Host "Would delete ($Label): $Path"; return }
    Write-Host "Deleting ($Label): $Path"
    Remove-Item -LiteralPath $Path -Recurse -Force
}

# 1. Safety check: everything must already be on GitHub.
if ($null -eq (Get-Command git -ErrorAction SilentlyContinue)) {
    Stop-Cleanup "git is not installed, so I cannot check that your work is on GitHub."
}
$inside = git rev-parse --is-inside-work-tree 2>$null
if ($LASTEXITCODE -ne 0 -or "$inside".Trim() -ne "true") { Stop-Cleanup "this folder is not a git repo." }
$dirty = git status --porcelain
if ($LASTEXITCODE -ne 0) { Stop-Cleanup "git status failed." }
if ($dirty) {
    Write-Host "These changes are not saved to GitHub:"
    $dirty | ForEach-Object { Write-Host "  $_" }
    Stop-Cleanup "ask Claude to 'save my work to GitHub' first."
}
$env:GIT_TERMINAL_PROMPT = "0"; $env:GCM_INTERACTIVE = "never"
git fetch -q 2>$null
if ($LASTEXITCODE -ne 0) { Stop-Cleanup "could not reach GitHub or you are not signed in. Ask Claude to run git fetch once, then try again." }
$upstream = git rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>$null
if ($LASTEXITCODE -ne 0 -or -not $upstream) { Stop-Cleanup "this branch is not linked to GitHub, so I cannot check that it is pushed." }
$ahead = git rev-list --count '@{u}..HEAD' 2>$null
if ($LASTEXITCODE -ne 0 -or -not $ahead) { Stop-Cleanup "could not compare this folder with GitHub." }
$ahead = "$ahead".Trim()
if ([int]$ahead -gt 0) { Stop-Cleanup "$ahead commit(s) are not pushed yet. Ask Claude to push them first." }
Write-Host "Git check passed: everything is saved on GitHub ($upstream)."

# 2. Optional: pip download cache (done first, while .venv's Python still exists).
if ($PurgePipCache) {
    $pyCmd = $null
    if (Test-Path -LiteralPath ".venv\Scripts\python.exe") { $pyCmd = (Resolve-Path -LiteralPath ".venv\Scripts\python.exe").Path }
    elseif (Get-Command py -ErrorAction SilentlyContinue) { $pyCmd = "py" }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { $pyCmd = "python" }
    $cacheDir = $null
    $cacheOk = $false
    if ($pyCmd) {
        $cacheDir = & $pyCmd -m pip cache dir 2>$null | Select-Object -Last 1
        $cacheOk = ($LASTEXITCODE -eq 0) -and $cacheDir -and (Test-Path -LiteralPath $cacheDir)
    }
    if ($cacheOk) {
        $bytes = (Get-ChildItem -LiteralPath $cacheDir -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum
        if ($null -eq $bytes) { $bytes = 0 }
        $gb = [math]::Round($bytes / 1GB, 2)
        if ($DryRun) {
            Write-Host "Would empty the pip download cache ($gb GB): $cacheDir"
        } else {
            Write-Host "Emptying the pip download cache ($gb GB): $cacheDir"
            & $pyCmd -m pip cache purge
            if ($LASTEXITCODE -ne 0) { Write-Host "pip cache purge failed. You can delete this folder by hand: $cacheDir" }
        }
    } else {
        Write-Host "pip cache: nothing to empty (or no Python found)."
    }
}

# 3. Python environments and __pycache__ folders (they rebuild with tools\setup_windows.ps1).
Remove-Target ".venv" "Python environment"
Remove-Target ".venv-demucs" "Python environment"
Get-ChildItem -Recurse -Directory -Force -Filter "__pycache__" -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '\\\.git\\|\\\.venv(-demucs)?\\' } |
    ForEach-Object { Remove-Target $_.FullName "__pycache__" }

# 4. work\ scratch. Audio is touched only when -DeleteAudio was given.
$media = @(".mp3", ".m4a", ".wav", ".mp4", ".webm", ".mkv", ".mov", ".opus", ".ogg", ".flac", ".aac", ".wma", ".aiff", ".aif", ".avi", ".m4v", ".flv", ".3gp", ".mpg", ".mpeg", ".ts", ".mts", ".wmv", ".mka", ".m4b", ".amr", ".caf")
$keepDirs = @("audio", "vocals")
if ($DeleteAudio) {
    foreach ($d in "work", "audio", "vocals") { Remove-Target $d "folder with audio, -DeleteAudio was given" }
} else {
    foreach ($d in "work\audio", "work\vocals", "audio", "vocals") {
        if (Test-Path -LiteralPath $d) { Write-Host "Kept $d (audio is never deleted without -DeleteAudio)" }
    }
    if (Test-Path -LiteralPath "work") {
        $workFull = (Get-Item -LiteralPath "work").FullName
        $kept = 0
        $files = @(Get-ChildItem -LiteralPath $workFull -Recurse -File -Force -ErrorAction SilentlyContinue)
        foreach ($f in $files) {
            $rel = $f.FullName.Substring($workFull.Length).TrimStart('\')
            $top = ($rel -split '\\')[0]
            if ($rel.Contains('\') -and ($keepDirs -contains $top)) { continue }
            if ($media -contains $f.Extension.ToLower()) { $kept++; continue }
            Remove-Target $f.FullName "scratch file in work"
        }
        if (-not $DryRun) {
            Get-ChildItem -LiteralPath $workFull -Recurse -Directory -Force -ErrorAction SilentlyContinue |
                Sort-Object { $_.FullName.Length } -Descending |
                ForEach-Object {
                    $rel = $_.FullName.Substring($workFull.Length).TrimStart('\')
                    $top = ($rel -split '\\')[0]
                    if (($keepDirs -notcontains $top) -and -not (Get-ChildItem -LiteralPath $_.FullName -Force)) {
                        Remove-Item -LiteralPath $_.FullName -Force
                    }
                }
        }
        if ($kept -gt 0) { Write-Host "Kept $kept audio/video file(s) inside work\ (never deleted without -DeleteAudio)." }
    }
}

# 5. Downloaded AI models: kept unless -DeleteModels was given.
$hub = Join-Path $env:USERPROFILE ".cache\huggingface\hub"
$models = "models--Systran--faster-whisper-large-v3", "models--Systran--faster-whisper-medium", "models--adefossez--HTDemucs"
$found = @($models | Where-Object { Test-Path -LiteralPath (Join-Path $hub $_) })
if ($found.Count -gt 0) {
    if ($DeleteModels) {
        $found | ForEach-Object { Remove-Target (Join-Path $hub $_) "AI model, -DeleteModels was given" }
    } else {
        Write-Host "AI models kept (they are deleted only with -DeleteModels, after the user says yes):"
        $found | ForEach-Object { Write-Host "  $hub\$_" }
    }
}

if ($DryRun) {
    Write-Host "Dry run finished. Nothing was deleted."
} else {
    Write-Host "Cleanup done. Audio and vocals were kept unless -DeleteAudio was given."
}
