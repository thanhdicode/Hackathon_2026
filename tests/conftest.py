"""Shared pytest fixtures for AutoQA tests.

Provides a session-managed demo server for E2E tests so they never skip.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Generator

import httpx
import pytest

ROOT = Path(__file__).resolve().parent.parent
DEMO_APP = ROOT / "fixtures" / "demo-app"


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_for_health(base_url: str, timeout: float = 30.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            resp = httpx.get(base_url, timeout=2.0)
            if resp.status_code == 200:
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False


@pytest.fixture(scope="session")
def demo_server_url() -> Generator[str, None, None]:
    """Start the demo Next.js app on a free port for the test session.

    Restores the buggy fixture, starts the server, waits for health check,
    and shuts down after tests. Fails with diagnostics if startup fails.
    """
    restore_script = ROOT / "scripts" / "restore_fixture.py"
    subprocess.run(
        [sys.executable, str(restore_script), "buggy"],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
        check=True,
    )

    port = _find_free_port()
    env = os.environ.copy()
    env["PORT"] = str(port)

    proc = subprocess.Popen(
        "npx next dev -p {}".format(port),
        cwd=str(DEMO_APP),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        shell=True,
    )

    base_url = f"http://127.0.0.1:{port}"

    try:
        if not _wait_for_health(base_url, timeout=30.0):
            stdout_data = ""
            stderr_data = ""
            try:
                stdout_data = proc.stdout.read() if proc.stdout else ""
                stderr_data = proc.stderr.read() if proc.stderr else ""
            except Exception:
                pass
            pytest.fail(
                f"Demo server failed to start on port {port}.\n"
                f"stdout: {stdout_data[:2000]}\n"
                f"stderr: {stderr_data[:2000]}"
            )

        yield base_url
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
