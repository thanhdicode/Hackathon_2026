"""MVP benchmark runner for multi-scenario defect detection and repair.

Runs the autonomous closed-loop flow against each scenario in the benchmark
manifest, records metrics, and produces a structured report.

Usage:
    python scripts/run_mvp_benchmark.py [--scenario coupon-discount|cart-quantity]
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "benchmarks" / "mvp" / "benchmark_manifest.json"
REPORT_PATH = REPO_ROOT / "benchmarks" / "mvp" / "benchmark_report.json"


def load_manifest() -> dict[str, Any]:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def run_scenario(scenario: dict[str, Any], execution_mode: str = "fallback") -> dict[str, Any]:
    """Run a single benchmark scenario and collect metrics."""
    scenario_id = scenario["id"]
    reset_cmd = scenario["reset_command"]

    print(f"\n{'='*60}")
    print(f"Scenario: {scenario_id}")
    print(f"Mode: {execution_mode}")
    print(f"{'='*60}")

    # Reset fixture to buggy state
    print(f"Resetting fixture: {reset_cmd}")
    parts = reset_cmd.split()
    result = subprocess.run(
        parts,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0:
        return {
            "scenario_id": scenario_id,
            "status": "FIXTURE_RESET_FAILED",
            "error": result.stderr,
            "metrics": {},
        }

    # Run the demo orchestrator using the fixture mode the demo expects
    demo_scenario = scenario.get("fixture_mode", scenario_id)
    demo_cmd = [sys.executable, "-m", "autoqa_orchestrator.human_web_demo",
                "--scenario", demo_scenario, "--mode", execution_mode]

    start_time = time.monotonic()
    result = subprocess.run(
        demo_cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=scenario.get("max_runtime_seconds", 300),
    )
    elapsed = time.monotonic() - start_time

    metrics: dict[str, Any] = {
        "duration_seconds": round(elapsed, 2),
        "exit_code": result.returncode,
        "execution_mode": execution_mode,
        "browser_engine": "playwright-fallback" if execution_mode == "fallback" else "browser-use",
        "code_agent_engine": "restricted-local" if execution_mode == "fallback" else "openhands",
        "real_model_invoked": execution_mode == "credentialed",
        "fallback_used": execution_mode == "fallback",
    }

    # Parse output for results
    try:
        output_lines = result.stdout.strip().split("\n")
        for line in output_lines:
            if line.startswith("RESULT:"):
                data = json.loads(line[7:])
                metrics.update(data)
    except Exception:
        pass

    # Determine status
    if result.returncode == 0:
        status = "PASSED"
    elif "BLOCKED_BY_CREDENTIAL" in result.stderr or "BLOCKED_BY_CREDENTIAL" in result.stdout:
        status = "BLOCKED_BY_CREDENTIAL"
    elif "BLOCKED_BY_INSTALLATION" in result.stderr or "BLOCKED_BY_INSTALLATION" in result.stdout:
        status = "BLOCKED_BY_INSTALLATION"
    elif "BLOCKED_BY_PLATFORM" in result.stderr or "BLOCKED_BY_PLATFORM" in result.stdout:
        status = "BLOCKED_BY_PLATFORM"
    else:
        status = "FAILED"

    return {
        "scenario_id": scenario_id,
        "status": status,
        "metrics": metrics,
        "stdout_tail": result.stdout[-2000:] if result.stdout else "",
        "stderr_tail": result.stderr[-2000:] if result.stderr else "",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run MVP benchmark")
    parser.add_argument("--scenario", type=str, default=None,
                        help="Specific scenario ID to run")
    parser.add_argument("--mode", type=str, default="fallback",
                        choices=["fallback", "credentialed"],
                        help="Execution mode")
    args = parser.parse_args()

    manifest = load_manifest()
    scenarios = manifest["scenarios"]
    if args.scenario:
        scenarios = [s for s in scenarios if s["id"] == args.scenario]
        if not scenarios:
            print(f"Unknown scenario: {args.scenario}")
            return 1

    results = []
    for scenario in scenarios:
        result = run_scenario(scenario, execution_mode=args.mode)
        results.append(result)

    report = {
        "version": manifest["version"],
        "execution_mode": args.mode,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "results": results,
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nReport saved to {REPORT_PATH}")

    # Print summary
    print(f"\n{'='*60}")
    print("BENCHMARK SUMMARY")
    print(f"{'='*60}")
    for r in results:
        print(f"  {r['scenario_id']}: {r['status']}")
    all_passed = all(r["status"] == "PASSED" for r in results)
    print(f"\nOverall: {'PASSED' if all_passed else 'INCOMPLETE'}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
