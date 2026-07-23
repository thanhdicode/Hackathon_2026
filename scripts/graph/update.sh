#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root"
command -v graphify >/dev/null || { echo 'graphify is not installed'; exit 2; }
graphify extract . --update
test -s graphify-out/graph.json
python3 - <<'PYCODE'
import json, subprocess
from pathlib import Path
head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
p=Path('graphify-out/STATUS.json')
data=json.loads(p.read_text()) if p.exists() else {}
data.update({'state':'READY','git_head':head})
p.write_text(json.dumps(data,indent=2)+'\n')
PYCODE
