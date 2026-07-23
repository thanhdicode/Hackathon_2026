$ErrorActionPreference = "Stop"
$root = (Resolve-Path "$PSScriptRoot\..\..").Path
Push-Location $root
New-Item -ItemType Directory -Force -Path "external" | Out-Null
& python3 "$PSScriptRoot\verify-references.py" --check-only | Out-Null

$repos = @{
    "browser-use" = "https://github.com/browser-use/browser-use.git"
    "openhands"   = "https://github.com/All-Hands-AI/OpenHands.git"
    "uxagent"     = "https://github.com/neuhai/UXAgent.git"
    "stagehand"   = "https://github.com/browserbase/stagehand.git"
}

foreach ($name in $repos.Keys) {
    $url = $repos[$name]
    $dest = "external/$name"
    if (Test-Path "$dest/.git") {
        Write-Host "SKIP $name already cloned; run update-references.ps1 to refresh"
        continue
    }
    if (Test-Path $dest) {
        throw "$dest exists but is not a git repo"
    }
    git clone --depth 1 $url $dest
}

& python3 "$PSScriptRoot\verify-references.py"
Pop-Location
