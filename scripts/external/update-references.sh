#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root"
python3 "$(dirname "$0")/verify-references.py" --check-only || true
for name in browser-use openhands uxagent stagehand; do
  dest="external/$name"
  if [ -d "$dest/.git" ]; then
    (cd "$dest" && git pull --depth 1 origin HEAD)
  else
    echo "WARN $dest not a git repo; run clone-references.sh first" >&2
  fi
done
python3 "$(dirname "$0")/verify-references.py"
