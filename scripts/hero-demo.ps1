# PowerShell equivalents for Makefile commands
# Usage: .\scripts\hero-demo.ps1 [command]

param(
    [Parameter(Position=0)]
    [string]$Command = "hero-demo"
)

$repoRoot = Split-Path -Parent $PSScriptRoot

switch ($Command) {
    "demo-install" {
        Push-Location "$repoRoot\fixtures\demo-app"
        pnpm install
        Pop-Location
    }
    "demo-start" {
        Push-Location "$repoRoot\fixtures\demo-app"
        pnpm dev
        Pop-Location
    }
    "demo-test" {
        Push-Location "$repoRoot\fixtures\demo-app"
        npx vitest run
        Pop-Location
    }
    "hero-demo" {
        Push-Location $repoRoot
        python -m autoqa_orchestrator.hero_demo --approve-patch --approve-local-apply
        Pop-Location
    }
    "hero-demo-reset" {
        python "$repoRoot\scripts\restore_fixture.py" buggy
    }
    "hero-demo-report" {
        $latest = Get-ChildItem "$repoRoot\artifacts\runs" -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latest) {
            $manifest = Join-Path $latest.FullName "manifest.json"
            if (Test-Path $manifest) {
                Get-Content $manifest
            } else {
                Write-Host "No manifest found in latest run"
            }
        } else {
            Write-Host "No runs found"
        }
    }
    default {
        Write-Host "Usage: .\scripts\hero-demo.ps1 [demo-install|demo-start|demo-test|hero-demo|hero-demo-reset|hero-demo-report]"
    }
}
