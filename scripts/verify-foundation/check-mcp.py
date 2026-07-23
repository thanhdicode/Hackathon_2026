#!/usr/bin/env python3
"""Verify .mcp.json servers and commands are documented."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MCP = ROOT / ".mcp.json"

def main() -> int:
    data = json.loads(MCP.read_text(encoding="utf-8"))
    servers = data.get("mcpServers", {})
    errors = []
    for name, cfg in servers.items():
        cmd = cfg.get("command")
        if not cmd:
            errors.append(f"{name} missing command")
            continue
        if shutil.which(cmd) is None:
            errors.append(f"{name} command {cmd} not found on PATH")
    if errors:
        for e in errors:
            print(f"ERROR {e}")
        return 1
    print("MCP check passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
