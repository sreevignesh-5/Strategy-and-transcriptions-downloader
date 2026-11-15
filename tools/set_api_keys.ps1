# Set the API keys for the NukeIt topic finder (.claude/skills/nukeit-topic-finder/scripts/api_listen.py)
# on THIS computer, as your own Windows user environment variables.
#
# Run it yourself, in PowerShell, from the repo folder:
#   powershell -ExecutionPolicy Bypass -File tools\set_api_keys.ps1          (type the keys)
#   powershell -ExecutionPolicy Bypass -File tools\set_api_keys.ps1 -Check   (see which keys are set; no values shown)
#
# You type the keys; the input is hidden. They stay on this computer only and are never written into the repo.
# Press Enter on an empty line to keep a key as it is. Open a NEW terminal afterwards, so the keys are read.
# How to get the keys: .claude/skills/nukeit-topic-finder/references/api_setup.md
# (Reddit must approve API access first, since Nov 2025; Instagram reads our own account's comments only.)

param([switch]$Check)

$names = @(
    @{ Name = "REDDIT_CLIENT_ID";     Secret = $true;  Help = "Reddit app id (under the app name at reddit.com/prefs/apps)" },
    @{ Name = "REDDIT_CLIENT_SECRET"; Secret = $true;  Help = "Reddit app secret" },
    @{ Name = "REDDIT_USERNAME";      Secret = $false; Help = "Your Reddit user name (goes into the user agent, as Reddit asks)" },
    @{ Name = "IG_ACCESS_TOKEN";      Secret = $true;  Help = "Instagram long-lived access token (lasts about 60 days)" },
    @{ Name = "IG_USER_ID";           Secret = $false; Help = "NukeIt's Instagram user id" },
    @{ Name = "IG_API_HOST";          Secret = $false; Help = "Leave empty for graph.facebook.com; type graph.instagram.com for an Instagram Login token" }
)

function Show-Status {
    foreach ($n in $names) {
        $v = [Environment]::GetEnvironmentVariable($n.Name, "User")
        if ([string]::IsNullOrEmpty($v)) { $state = "not set" } else { $state = "set" }
        Write-Host ("  {0,-22} {1}" -f $n.Name, $state)
    }
}

if ($Check) {
    Write-Host "API keys for the topic finder on this computer (values are never shown):"
    Show-Status
    exit 0
}

Write-Host "Type each key and press Enter. Press Enter on an empty line to keep it as it is."
foreach ($n in $names) {
    Write-Host ""
    Write-Host ("{0}: {1}" -f $n.Name, $n.Help)
    if ($n.Secret) {
        $sec = Read-Host -AsSecureString "  value (hidden)"
        $ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
        try { $val = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr) }
        finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr) }
    } else {
        $val = Read-Host "  value"
    }
    if (-not [string]::IsNullOrWhiteSpace($val)) {
        [Environment]::SetEnvironmentVariable($n.Name, $val.Trim(), "User")
        Write-Host "  saved for this Windows user"
    } else {
        Write-Host "  kept as it was"
    }
    $val = $null
}
Write-Host ""
Write-Host "Done. Which keys are set now:"
Show-Status
Write-Host ""
Write-Host "Open a NEW terminal, then test with:"
Write-Host "  python .claude\skills\nukeit-topic-finder\scripts\api_listen.py"
Write-Host "It should say 'read: ...' for each source whose keys work, or 'stopped: ...' with the reason."
