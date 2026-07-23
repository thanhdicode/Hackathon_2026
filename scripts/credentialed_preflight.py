#!/usr/bin/env python3
"""Credentialed environment preflight.

Reports the status of browser-use, OpenHands, and Graphify installations
and configuration without executing any paid model calls.
"""

from __future__ import annotations

import os
import platform
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


class Status:
    READY = "READY"
    MISSING_CREDENTIAL = "MISSING_CREDENTIAL"
    MISSING_INSTALLATION = "MISSING_INSTALLATION"
    PLATFORM_BLOCKED = "PLATFORM_BLOCKED"
    CONFIGURATION_INVALID = "CONFIGURATION_INVALID"


def run(cmd: list[str] | str, shell: bool = False, timeout: float = 60.0) -> tuple[int, str, str]:
    """Run a command and return (exit_code, stdout, stderr)."""
    try:
        if isinstance(cmd, str):
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=True,
                timeout=timeout,
                cwd=str(REPO_ROOT),
            )
        else:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=False,
                timeout=timeout,
                cwd=str(REPO_ROOT),
            )
        return result.returncode, result.stdout or "", result.stderr or ""
    except subprocess.TimeoutExpired:
        return -1, "", "command timed out"
    except Exception as exc:  # noqa: BLE001
        return -1, "", str(exc)


def is_windows() -> bool:
    return platform.system() == "Windows"


def venv_python() -> Path:
    """Return the path to the browser-use venv Python interpreter."""
    if is_windows():
        return REPO_ROOT / ".venv-browser-use" / "Scripts" / "python.exe"
    return REPO_ROOT / ".venv-browser-use" / "bin" / "python"


def venv_browser_use_cli() -> Path:
    """Return the path to the browser-use CLI in the venv."""
    if is_windows():
        return REPO_ROOT / ".venv-browser-use" / "Scripts" / "browser-use.exe"
    return REPO_ROOT / ".venv-browser-use" / "bin" / "browser-use"


def check_browser_use_installed() -> tuple[str, str]:
    """Check that browser-use is installed in the isolated venv."""
    py = venv_python()
    if not py.exists():
        return Status.MISSING_INSTALLATION, "venv .venv-browser-use not found"

    code = "import importlib.metadata; print(importlib.metadata.version('browser-use'))"
    exit_code, stdout, stderr = run([str(py), "-c", code])
    version = stdout.strip().splitlines()[0] if stdout.strip() else ""
    if exit_code == 0 and version:
        return Status.READY, f"browser-use {version}"
    return Status.MISSING_INSTALLATION, f"browser-use not importable: {stderr[:200]}"


def check_browser_executable() -> tuple[str, str]:
    """Check that the Playwright/Chrome browser executable is installed."""
    cli = venv_browser_use_cli()
    if not cli.exists():
        return Status.MISSING_INSTALLATION, "browser-use CLI not found"

    exit_code, stdout, stderr = run([str(cli), "doctor"])
    output = f"{stdout}\n{stderr}"
    if re.search(r"\[\s*ok\s*\].*chrome|running", output, re.IGNORECASE):
        return Status.READY, "chrome executable present"
    if "chrome" in output.lower():
        return Status.MISSING_INSTALLATION, f"chrome check failed: {stderr[:200]}"
    return Status.MISSING_INSTALLATION, "browser doctor could not verify chrome"


def check_browser_use_credentials() -> tuple[str, str]:
    """Check that browser-use model credentials are configured."""
    if os.environ.get("AUTOQA_LLM_API_KEY"):
        return Status.READY, "AUTOQA_LLM_API_KEY set"

    provider = os.environ.get("AUTOQA_LLM_PROVIDER", "openai").lower()
    key_map = {
        "google": "GEMINI_API_KEY",
        "openai": "OPENAI_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY",
    }
    key_var = key_map.get(provider, "OPENAI_API_KEY")
    if os.environ.get(key_var):
        return Status.READY, f"{key_var} set for provider {provider}"

    return Status.MISSING_CREDENTIAL, "AUTOQA_LLM_API_KEY or provider-specific key required"


def check_wsl_available() -> tuple[str, str]:
    """Check that WSL2 is available on Windows."""
    if not is_windows():
        return Status.READY, "WSL not required on this platform"

    # wsl.exe emits UTF-16LE output; decode it explicitly.
    try:
        result = subprocess.run(
            ["wsl", "--version"],
            capture_output=True,
            timeout=10,
            cwd=str(REPO_ROOT),
        )
        stdout = result.stdout.decode("utf-16le", errors="replace").replace("\x00", "")
        stderr = result.stderr.decode("utf-16le", errors="replace").replace("\x00", "")
    except Exception as exc:  # noqa: BLE001
        return Status.PLATFORM_BLOCKED, f"WSL2 check failed: {exc}"

    if result.returncode == 0 and "WSL version" in stdout:
        return Status.READY, "WSL2 available"
    return Status.PLATFORM_BLOCKED, "WSL2 not available"


def check_openhands_installed() -> tuple[str, str]:
    """Check that OpenHands is installed and runnable via WSL2 on Windows."""
    if is_windows():
        # Ensure WSL path includes the uv tool bin directory.
        exit_code, stdout, stderr = run(
            ["wsl", "bash", "-lc", "PATH=/root/.local/bin:/usr/bin:/bin openhands --version"]
        )
        output = f"{stdout}\n{stderr}"
        match = re.search(r"OpenHands CLI\s+([\d.]+)", output)
        if exit_code == 0 and match:
            return Status.READY, f"OpenHands CLI {match.group(1)}"
        return Status.MISSING_INSTALLATION, "OpenHands not found in WSL2"

    # Non-Windows: check native CLI
    exit_code, stdout, stderr = run(["openhands", "--version"])
    match = re.search(r"OpenHands CLI\s+([\d.]+)", stdout)
    if exit_code == 0 and match:
        return Status.READY, f"OpenHands CLI {match.group(1)}"
    return Status.MISSING_INSTALLATION, "OpenHands not found"


def check_openhands_llm_configured() -> tuple[str, str]:
    """Check that OpenHands LLM settings are configured."""
    llm_key = os.environ.get("LLM_API_KEY", "")
    llm_model = os.environ.get("LLM_MODEL", "")

    if not llm_key and not llm_model:
        return Status.MISSING_CREDENTIAL, "LLM_API_KEY and LLM_MODEL not set"
    if not llm_key:
        return Status.MISSING_CREDENTIAL, "LLM_API_KEY not set"
    if not llm_model:
        return Status.CONFIGURATION_INVALID, "LLM_MODEL not set"

    return Status.READY, f"LLM_MODEL={llm_model}"


def check_graphify_installed() -> tuple[str, str]:
    """Check that Graphify is installed."""
    exit_code, stdout, stderr = run(["graphify", "--version"])
    version = stdout.strip().splitlines()[0] if stdout.strip() else ""
    if exit_code == 0 and version:
        return Status.READY, version
    return Status.MISSING_INSTALLATION, f"graphify not runnable: {stderr[:200]}"


def check_graphify_graph_generated() -> tuple[str, str]:
    """Check that a real Graphify graph has been generated."""
    graph_json = REPO_ROOT / "graphify-out" / "graph.json"
    if graph_json.exists() and graph_json.stat().st_size > 0:
        return Status.READY, f"{graph_json.name} generated ({graph_json.stat().st_size} bytes)"
    return Status.MISSING_INSTALLATION, "graphify-out/graph.json not found or empty"


def main() -> int:
    checks = [
        ("browser-use installed", check_browser_use_installed()),
        ("browser executable installed", check_browser_executable()),
        ("browser-use model credential configured", check_browser_use_credentials()),
        ("OpenHands installed", check_openhands_installed()),
        ("WSL available", check_wsl_available()),
        ("OpenHands LLM configured", check_openhands_llm_configured()),
        ("Graphify installed", check_graphify_installed()),
        ("Graphify graph generated", check_graphify_graph_generated()),
    ]

    max_label = max(len(label) for label, _ in checks)
    non_ready = []
    for label, (status, detail) in checks:
        print(f"{label:<{max_label}} : {status:<22} | {detail}")
        if status != Status.READY:
            non_ready.append((label, status))

    print("-" * 80)

    # Determine overall status.
    statuses = {status for _, (status, _) in checks}
    if statuses == {Status.READY}:
        print("HACKATHON_MVP_READY")
        return 0

    blocker_statuses = {Status.MISSING_INSTALLATION, Status.PLATFORM_BLOCKED, Status.CONFIGURATION_INVALID}
    if not (statuses & blocker_statuses) and Status.MISSING_CREDENTIAL in statuses:
        print("HACKATHON_MVP_BLOCKED_BY_CREDENTIAL")
        return 0

    worst = next(
        (s for s in [Status.CONFIGURATION_INVALID, Status.PLATFORM_BLOCKED, Status.MISSING_INSTALLATION, Status.MISSING_CREDENTIAL]
         if s in statuses),
        Status.MISSING_INSTALLATION,
    )
    print(f"HACKATHON_MVP_ENVIRONMENT_NOT_READY: {worst}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
