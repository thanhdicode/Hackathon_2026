#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXTERNAL = ROOT / "external"
LOCK_FILE = EXTERNAL / "REFERENCE_LOCK.json"
AUDIT_FILE = ROOT / "docs" / "research" / "EXTERNAL-REPOSITORY-AUDIT.md"

REPOS = {
    "browser-use": "https://github.com/browser-use/browser-use.git",
    "openhands": "https://github.com/All-Hands-AI/OpenHands.git",
    "uxagent": "https://github.com/neuhai/UXAgent.git",
    "stagehand": "https://github.com/browserbase/stagehand.git",
}


def _detect_license(dest: Path) -> str | None:
    for name in ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"]:
        p = dest / name
        if p.exists():
            text = p.read_text(encoding="utf-8", errors="ignore")
            first = " ".join(text.splitlines()[:8]).upper()
            for token in ["MIT", "APACHE", "APACHE-2.0", "BSD", "GPL", "AGPL", "MOZILLA"]:
                if token in first:
                    return token
            return "License file present; identifier not detected in header"
    pyproject = dest / "pyproject.toml"
    if pyproject.exists():
        text = pyproject.read_text(encoding="utf-8", errors="ignore")
        for pattern in [r'license\s*=\s*["\']([^"\']+)["\']', r'license\s*=\s*\{\s*text\s*=\s*["\']([^"\']+)["\']']:
            m = re.search(pattern, text, re.IGNORECASE)
            if m:
                return m.group(1)
    readme = dest / "README.md"
    if readme.exists():
        first = " ".join(readme.read_text(encoding="utf-8", errors="ignore").splitlines()[:15]).upper()
        for token in ["MIT LICENSE", "APACHE LICENSE", "BSD LICENSE", "GPL LICENSE", "AGPL LICENSE"]:
            if token in first:
                return token.split()[0]
    return None


def _commit(dest: Path) -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=dest, text=True
        ).strip()
        return out
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def _is_cloned(name: str) -> bool:
    dest = EXTERNAL / name
    return dest.exists() and (dest / ".git").exists()


def _probe_remote(url: str) -> tuple[bool, str]:
    try:
        subprocess.run(
            ["git", "ls-remote", "--heads", url],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=30,
        )
        return True, ""
    except FileNotFoundError:
        return False, "git is not available"
    except subprocess.TimeoutExpired:
        return False, "timeout probing remote"
    except subprocess.CalledProcessError as exc:
        return False, f"remote probe failed: {exc}"


def _build_entry(name: str, url: str) -> dict:
    dest = EXTERNAL / name
    if not _is_cloned(name):
        return {
            "name": name,
            "repository": url,
            "commit": None,
            "license": None,
            "purpose": "reference and adapter development",
            "runtime_integration": "pinned package behind adapter",
            "cloned_at": None,
            "status": "NOT_CLONED",
        }
    return {
        "name": name,
        "repository": url,
        "commit": _commit(dest),
        "license": _detect_license(dest),
        "purpose": "reference and adapter development",
        "runtime_integration": "pinned package behind adapter",
        "cloned_at": datetime.now(timezone.utc).isoformat(),
        "status": "CLONED",
    }


def _check_only() -> int:
    missing = []
    for name, url in REPOS.items():
        reachable, reason = _probe_remote(url)
        if not reachable:
            print(f"UNREACHABLE {name}: {reason}")
            missing.append(name)
        else:
            print(f"REACHABLE {name}")
    return 1 if missing else 0


def _verify() -> int:
    EXTERNAL.mkdir(parents=True, exist_ok=True)
    lock = []
    audit_lines = [
        "# External Repository Audit",
        "",
        "Reference clones for adapter and architecture intelligence.",
        "",
        "| Name | Repository | Commit | License | Status |",
        "|---|---|---|---|---|",
    ]
    all_ok = True
    for name, url in REPOS.items():
        reachable, reason = _probe_remote(url)
        if not reachable:
            print(f"UNREACHABLE {name}: {reason}")
            all_ok = False
        entry = _build_entry(name, url)
        lock.append(entry)
        commit = entry.get("commit") or "-"
        license_ = entry.get("license") or "-"
        status = entry.get("status", "UNKNOWN")
        audit_lines.append(f"| {name} | {url} | {commit} | {license_} | {status} |")
    LOCK_FILE.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)
    AUDIT_FILE.write_text("\n".join(audit_lines) + "\n", encoding="utf-8")
    if not all_ok:
        print("verify-references: one or more remotes not reachable")
        return 2
    print(f"verify-references: wrote {LOCK_FILE} and {AUDIT_FILE}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    if args.check_only:
        return _check_only()
    return _verify()


if __name__ == "__main__":
    raise SystemExit(main())
