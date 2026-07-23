# final-demo.ps1 — One-command final demo for AutoQA MVP
# Usage:
#   .\scripts\final-demo.ps1 -Scenario coupon-buggy -Mode fallback
#   .\scripts\final-demo.ps1 -Scenario quantity-buggy -Mode credentialed

param(
    [Parameter()]
    [ValidateSet("coupon-buggy", "quantity-buggy")]
    [string]$Scenario = "coupon-buggy",

    [Parameter()]
    [ValidateSet("fallback", "credentialed", "auto")]
    [string]$Mode = "auto"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot

Write-Host "`n=== AutoQA Final Demo ===" -ForegroundColor Cyan
Write-Host "Scenario: $Scenario"
Write-Host "Mode: $Mode"
Write-Host ""

# Auto-detect credentials
if ($Mode -eq "auto") {
    $hasKey = $env:AUTOQA_LLM_API_KEY -or $env:GEMINI_API_KEY -or $env:OPENAI_API_KEY -or $env:ANTHROPIC_API_KEY
    if ($hasKey) {
        $Mode = "credentialed"
        Write-Host "API keys detected — using credentialed mode" -ForegroundColor Green
    } else {
        $Mode = "fallback"
        Write-Host "No API keys detected — using fallback mode" -ForegroundColor Yellow
    }
}

# Record execution metadata
$executionMeta = @{
    execution_mode = $Mode
    browser_engine = if ($Mode -eq "credentialed") { "browser-use" } else { "playwright-fallback" }
    model_provider = $env:AUTOQA_LLM_PROVIDER ?? "none"
    code_agent_engine = if ($Mode -eq "credentialed") { "openhands" } else { "restricted-local" }
    real_model_invoked = ($Mode -eq "credentialed")
    fallback_used = ($Mode -eq "fallback")
}

Write-Host "Execution metadata:"
$executionMeta.GetEnumerator() | ForEach-Object { Write-Host "  $($_.Key): $($_.Value)" }

# Restore fixture
Write-Host "`nRestoring fixture: $Scenario" -ForegroundColor Cyan
python scripts/restore_fixture.py $Scenario
if ($LASTEXITCODE -ne 0) { Write-Host "Fixture restore failed" -ForegroundColor Red; exit 1 }

# Run demo
Write-Host "`nRunning demo..." -ForegroundColor Cyan
python -m autoqa_orchestrator.human_web_demo --approve-patch --scenario $Scenario --mode $Mode
$demoExit = $LASTEXITCODE

# Print result
Write-Host "`n=== Demo Complete ===" -ForegroundColor Cyan
Write-Host "Exit code: $demoExit"
if ($demoExit -eq 0 -and $Mode -eq "credentialed") {
    Write-Host "Status: HACKATHON_MVP_READY" -ForegroundColor Green
} elseif ($demoExit -eq 0 -and $Mode -eq "fallback") {
    Write-Host "Status: HACKATHON_MVP_BLOCKED_BY_CREDENTIAL" -ForegroundColor Yellow
} else {
    Write-Host "Status: HACKATHON_MVP_BLOCKED" -ForegroundColor Red
}

exit $demoExit
