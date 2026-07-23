$ErrorActionPreference = "Stop"
$root = (Resolve-Path "$PSScriptRoot\..\..").Path
Push-Location $root
& python3 "$PSScriptRoot\verify-references.py" --check-only | Out-Null

$names = @("browser-use", "openhands", "uxagent", "stagehand")
foreach ($name in $names) {
    $dest = "external/$name"
    if (Test-Path "$dest/.git") {
        Push-Location $dest
        git pull --depth 1 origin HEAD
        Pop-Location
    } else {
        Write-Warning "$dest not a git repo; run clone-references.ps1 first"
    }
}

& python3 "$PSScriptRoot\verify-references.py"
Pop-Location
