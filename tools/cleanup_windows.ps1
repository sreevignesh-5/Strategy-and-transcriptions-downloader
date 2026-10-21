# Frees disk space after transcribing. Push your work to GitHub FIRST.
# Run:  powershell -ExecutionPolicy Bypass -File tools\cleanup_windows.ps1
# Deletes: .venv (~2.4 GB), .venv-demucs (~4.4 GB), work\ (audio/vocals), __pycache__.
# Asks before deleting the downloaded AI models (~4.4 GB in your user folder).

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

$dirty = git status --porcelain
if ($dirty) { Write-Host "WARNING: you have unsaved changes not pushed to GitHub:"; $dirty; Write-Host "Ask Claude to 'save my work to GitHub' first."; exit 1 }

foreach ($d in ".venv", ".venv-demucs", "work", "audio", "vocals") {
    if (Test-Path $d) { Write-Host "Deleting $d ..."; Remove-Item -Recurse -Force $d }
}
Get-ChildItem -Recurse -Directory -Filter __pycache__ | Remove-Item -Recurse -Force

$hub = Join-Path $env:USERPROFILE ".cache\huggingface\hub"
$models = "models--Systran--faster-whisper-large-v3", "models--Systran--faster-whisper-medium", "models--adefossez--HTDemucs"
$found = $models | Where-Object { Test-Path (Join-Path $hub $_) }
if ($found) {
    Write-Host "Downloaded AI models found (they re-download automatically next time):"
    $found | ForEach-Object { Write-Host "  $hub\$_" }
    $ans = Read-Host "Delete them too? (y/n)"
    if ($ans -eq "y") { $found | ForEach-Object { Remove-Item -Recurse -Force (Join-Path $hub $_) }; Write-Host "Models deleted." }
}
Write-Host "Cleanup done."
