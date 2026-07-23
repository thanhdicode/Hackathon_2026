#!/usr/bin/env bash
set -euo pipefail
command -v qodercli >/dev/null || { echo 'qodercli missing; run install-tools.sh --qoder'; exit 2; }
python3 tests/foundation/validate_foundation.py --allow-external-blockers --only-qoder
printf '\nProject assets created:\n'
printf '  Skills: %s\n' "$(find .qoder/skills -name SKILL.md | wc -l)"
printf '  Agents: %s\n' "$(find .qoder/agents -name '*.md' | wc -l)"
printf '  Rules : %s chars\n' "$(find .qoder/rules -name '*.md' -print0 | xargs -0 cat | wc -m)"
echo 'Open a new Qoder session, then run /skills reload, /skills, and /mcp reload.'
