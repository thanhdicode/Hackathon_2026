#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root"
mkdir -p external
python3 "$(dirname "$0")/verify-references.py" --check-only || true
# Idempotent clone of reference repositories.
declare -A repos=(
  [browser-use]="https://github.com/browser-use/browser-use.git"
  [openhands]="https://github.com/All-Hands-AI/OpenHands.git"
  [uxagent]="https://github.com/neuhai/UXAgent.git"
  [stagehand]="https://github.com/browserbase/stagehand.git"
)
for name in "${!repos[@]}"; do
  url="${repos[$name]}"
  dest="external/$name"
  if [ -d "$dest/.git" ]; then
    echo "SKIP $name already cloned; run update-references.sh to refresh"
    continue
  fi
  if [ -e "$dest" ]; then
    echo "ERROR $dest exists but is not a git repo" >&2
    exit 1
  fi
  git clone --depth 1 "$url" "$dest"
done
python3 "$(dirname "$0")/verify-references.py"
