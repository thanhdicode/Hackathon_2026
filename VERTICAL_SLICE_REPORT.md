# Vertical Slice Report — Hero Demo

## Summary

This report documents the first real end-to-end vertical slice of the AutoQA Closed-Loop Product Tester. The slice demonstrates a complete bug detection → reproduction → localization → patch → verification cycle on a seeded defect in a Next.js demo application.

## Seeded Defect

- **Application:** Next.js demo app at `fixtures/demo-app/`
- **Bug location:** `src/lib/pricing.ts` — `calculateDiscount()`
- **Coupon code:** `SAVE10` (10% discount)
- **Bug:** Fixed 10,000 VND discount instead of 10% of subtotal
- **Expected behavior:** `discount = Math.round(subtotal * 0.10)`
- **Symptom:** Subtotal 200,000 VND → discount should be 20,000 VND but returns 10,000 VND

## Closed-Loop Flow

The orchestrator state machine transitions through all phases:

```
INGEST → ANALYZE_REPOSITORY → MODEL_PRODUCT → PLAN_JOURNEY →
EXECUTE_BROWSER → COLLECT_EVIDENCE → JUDGE_RESULT →
REPRODUCE_BUG → LOCALIZE_SOURCE → PROPOSE_PATCH →
HUMAN_PATCH_APPROVAL → APPLY_PATCH → BUILD → VERIFY →
REGRESSION → HUMAN_MERGE_APPROVAL → REMEMBER → COMPLETE
```

## Components Implemented

### 1. Demo Application (`fixtures/demo-app/`)
- Next.js 14 with TypeScript strict mode, Tailwind CSS
- Product catalog with add-to-cart (p1: 80,000 VND, p2: 120,000 VND)
- Checkout page with coupon input and `data-testid` attributes for Playwright
- Vitest unit tests including failing business invariant test
- Port: 3111

### 2. Playwright Adapter (`services/browser-worker/`)
- Real browser automation using Playwright sync API
- Navigates to demo app, clicks add-to-cart buttons, fills coupon, reads values
- Captures screenshots, DOM snapshots, console events, network requests, traces
- Produces structured `JourneyExecutionResult` with observations

### 3. Evidence Collection
- Artifact directory structure: `artifacts/runs/{run_id}/before/`, `after/`, `localization/`, `patch/`
- SHA256 hashing for evidence freezing
- Console, network, DOM, screenshot artifacts saved as JSON/PNG

### 4. Reproduction Loop
- Two consecutive journey executions confirm the same failure
- `ReproduceGuard` validates: reproduced, deterministic assertion, expected behavior, bounded scope, source candidates, frozen evidence
- Tests prove: patch rejected after one observation, rejected without assertion, allowed after verified reproduction

### 5. Fault Localizer (`services/fault-localizer/`)
- Deterministic TypeScript source analysis (not LLM-based)
- Signals: function declaration match, coupon constant match, discount/subtotal pattern, fixed-amount assignment pattern
- Returns ranked candidates with scores and localization signals
- Correctly identifies `src/lib/pricing.ts` → `calculateDiscount` as top candidate

### 6. Patch Worker (`services/patch-worker/`)
- `LocalPatchAdapter` behind `CodeAgentPort`
- Restricted scope: only `pricing.ts` files allowed
- Max 5 changed lines enforced
- Replaces `const discountVnd = 10000;` with `const discountVnd = Math.round(subtotalVnd * COUPON_DISCOUNT_RATE);`
- Generates unified diff

### 7. Verification (`services/verifier/`)
- `PlaywrightReplay` replays the hero journey after patching
- Checks observed values against business invariant (subtotal=200000, discount=20000, total=180000)
- `PatchAcceptanceGate` validates all 12 criteria including human approval

### 8. Hero Demo Orchestrator (`services/orchestrator/`)
- `hero_demo.py` connects all components in a single closed-loop flow
- Manages demo app lifecycle (start/stop)
- Restores buggy fixture before run
- Saves manifest with before/after values and state transitions

### 9. Control Plane (`services/control-plane/`)
- FastAPI with endpoints: `POST /api/runs`, `GET /api/runs/{id}`, `GET /api/runs/{id}/events`, `GET /api/runs/{id}/artifacts`

### 10. Dashboard (`apps/web/`)
- Updated to show run status, before/after comparison, state transitions, errors
- Polls control plane API, falls back to sample data when API not running

## Test Results

- **Python unit tests:** 61 passed, 2 skipped (E2E requires running demo app)
- **Demo app TypeScript:** Typecheck passes, build passes
- **Demo app Vitest:** 3 passed, 1 failed (seeded bug — red phase confirmed)
- **Foundation validation:** PASS_WITH_EXTERNAL_BLOCKERS (0 errors)

## How to Run

```bash
# Install demo app dependencies
make demo-install

# Run the hero demo (requires Playwright browsers installed)
make hero-demo

# Reset the demo app to buggy state
make hero-demo-reset

# Start demo app manually
make demo-start

# Run demo app tests
make demo-test
```

PowerShell equivalents:
```powershell
.\scripts\hero-demo.ps1 demo-install
.\scripts\hero-demo.ps1 hero-demo
.\scripts\hero-demo.ps1 hero-demo-reset
```

## Safety Guarantees

- No auto-merge or deployment
- ReproduceGuard blocks patching before reproduction
- PatchAcceptanceGate blocks acceptance without all 12 criteria
- Patch scope restricted to `pricing.ts` only
- Max 5 changed lines enforced
- Human approval required for patch and merge
- No bug-revealing comments in source code
- No hardcoded absolute paths
