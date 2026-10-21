# Frees disk space after transcribing. Push your work to GitHub FIRST.
# Run:  powershell -ExecutionPolicy Bypass -File tools\cleanup_windows.ps1 [-DeleteModels] [-KeepAudio]
# Deletes: .venv (~2.4 GB), .venv-demucs (~4.4 GB), work\ (audio/vocals), __pycache__.
#   -KeepAudio      keep work\audio and work\vocals (and any audio\, vocals\ folders)
#   -DeleteModels   also delete the downloaded AI models (~4.4 GB in your user folder)
# Without -DeleteModels it only lists the models; they re-download automatically when needed.
param([switch]$DeleteModels, [switch]$KeepAudio)

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

$dirty = git status --porcelain
if ($dirty) { Write-Host "WARNING: you have unsaved changes not pushed to GitHub:"; $dirty; Write-Host "Ask Claude to 'save my work to GitHub' first."; exit 1 }
git fetch -q origin 2>$null
$ahead = git rev-list --count origin/main..HEAD 2>$null
if ($ahead -and [int]$ahead -gt 0) { Write-Host "WARNING: $ahead commit(s) not pushed yet. Run 'git push' first."; exit 1 }

$targets = @(".venv", ".venv-demucs")
if ($KeepAudio) {
    if (Test-Path "work") { Get-ChildItem "work" | Where-Object { $_.Name -notin @("audio", "vocals") } | Remove-Item -Recurse -Force }
} else {
    $targets += @("work", "audio", "vocals")
}
foreach ($d in $targets) {
    if (Test-Path $d) { Write-Host "Deleting $d ..."; Remove-Item -Recurse -Force $d }
}
Get-ChildItem -Recurse -Directory -Filter __pycache__ | Remove-Item -Recurse -Force

$hub = Join-Path $env:USERPROFILE ".cache\huggingface\hub"
$models = "models--Systran--faster-whisper-large-v3", "models--Systran--faster-whisper-medium", "models--adefossez--HTDemucs"
$found = $models | Where-Object { Test-Path (Join-Path $hub $_) }
if ($found) {
    if ($DeleteModels) {
        $found | ForEach-Object { Write-Host "Deleting model $_ ..."; Remove-Item -Recurse -Force (Join-Path $hub $_) }
    } else {
        Write-Host "Downloaded AI models kept (re-run with -DeleteModels to remove them):"
        $found | ForEach-Object { Write-Host "  $hub\$_" }
    }
}
Write-Host "Cleanup done."
