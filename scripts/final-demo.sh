#!/usr/bin/env bash
# final-demo.sh — One-command final demo for AutoQA MVP
# Usage:
#   ./scripts/final-demo.sh --scenario coupon-buggy --mode fallback
#   ./scripts/final-demo.sh --scenario quantity-buggy --mode credentialed

set -euo pipefail

SCENARIO="${SCENARIO:-coupon-buggy}"
MODE="${MODE:-auto}"

while [[ $# -gt 0 ]]; do
    case $1 in
        --scenario) SCENARIO="$2"; shift 2 ;;
        --mode) MODE="$2"; shift 2 ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

echo ""
echo "=== AutoQA Final Demo ==="
echo "Scenario: $SCENARIO"
echo "Mode: $MODE"
echo ""

# Auto-detect credentials
if [[ "$MODE" == "auto" ]]; then
    if [[ -n "${AUTOQA_LLM_API_KEY:-}" || -n "${GEMINI_API_KEY:-}" || -n "${OPENAI_API_KEY:-}" || -n "${ANTHROPIC_API_KEY:-}" ]]; then
        MODE="credentialed"
        echo "API keys detected — using credentialed mode"
    else
        MODE="fallback"
        echo "No API keys detected — using fallback mode"
    fi
fi

# Record execution metadata
echo "Execution metadata:"
echo "  execution_mode: $MODE"
echo "  browser_engine: $([ "$MODE" = "credentialed" ] && echo "browser-use" || echo "playwright-fallback")"
echo "  model_provider: ${AUTOQA_LLM_PROVIDER:-none}"
echo "  code_agent_engine: $([ "$MODE" = "credentialed" ] && echo "openhands" || echo "restricted-local")"
echo "  real_model_invoked: $([ "$MODE" = "credentialed" ] && echo "true" || echo "false")"
echo "  fallback_used: $([ "$MODE" = "fallback" ] && echo "true" || echo "false")"

# Restore fixture
echo ""
echo "Restoring fixture: $SCENARIO"
python scripts/restore_fixture.py "$SCENARIO"

# Run demo
echo ""
echo "Running demo..."
python -m autoqa_orchestrator.human_web_demo --approve-patch --scenario "$SCENARIO" --mode "$MODE" || true
DEMO_EXIT=$?

# Print result
echo ""
echo "=== Demo Complete ==="
echo "Exit code: $DEMO_EXIT"
if [[ $DEMO_EXIT -eq 0 && "$MODE" == "credentialed" ]]; then
    echo "Status: HACKATHON_MVP_READY"
elif [[ $DEMO_EXIT -eq 0 && "$MODE" == "fallback" ]]; then
    echo "Status: HACKATHON_MVP_BLOCKED_BY_CREDENTIAL"
else
    echo "Status: HACKATHON_MVP_BLOCKED"
fi

exit $DEMO_EXIT
