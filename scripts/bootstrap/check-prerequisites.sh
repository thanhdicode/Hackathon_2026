#!/usr/bin/env bash
set -uo pipefail
missing=0
check() {
  local name="$1" cmd="$2"
  if command -v "$cmd" >/dev/null 2>&1; then
    printf 'OK      %-12s %s\n' "$name" "$(command -v "$cmd")"
  else
    printf 'MISSING %-12s\n' "$name"
    missing=1
  fi
}
check Git git
check Node node
check npm npm
check Python python3
check uv uv
check Docker docker
check Qoder qodercli
check Graphify graphify
check GraphifyMCP graphify-mcp
if command -v pnpm >/dev/null 2>&1; then
  printf 'OK      %-12s %s\n' pnpm "$(command -v pnpm)"
else
  printf 'OPTIONAL %-12s use corepack enable when dashboard work begins\n' pnpm
fi
exit "$missing"
