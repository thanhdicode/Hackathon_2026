#!/usr/bin/env bash
set -euo pipefail
question="${1:-}"
[[ -n "$question" ]] || { echo "Usage: $0 'question'"; exit 2; }
test -s graphify-out/graph.json || { echo 'graph missing; run make graph'; exit 2; }
graphify query "$question" --budget 1800 --graph graphify-out/graph.json
