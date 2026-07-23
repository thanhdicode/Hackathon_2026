#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root"
command -v graphify >/dev/null || { echo 'graphify is not installed'; exit 2; }
graphify extract . --force
test -s graphify-out/graph.json
test -s graphify-out/GRAPH_REPORT.md
test -s graphify-out/graph.html
python3 - <<'PYCODE'
import json, subprocess
from pathlib import Path
head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
Path('graphify-out/STATUS.json').write_text(json.dumps({'state':'READY','git_head':head,'verified_artifacts':['graph.json','GRAPH_REPORT.md','graph.html']},indent=2)+'\n')
PYCODE
