#!/usr/bin/env bash
set -euo pipefail
command -v graphify >/dev/null || { echo 'graphify missing; run install-tools.sh --graphify'; exit 2; }
./scripts/graph/build.sh
./scripts/graph/query.sh 'what are the main AutoQA architecture boundaries?'
