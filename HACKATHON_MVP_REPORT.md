# AutoQA Hackathon MVP Report

## Status: `HACKATHON_MVP_BLOCKED_BY_CREDENTIAL`

The full real-integration architecture is implemented and verified with 154 passing tests.
Real model-backed execution (browser-use + OpenHands) is ready but requires API credentials
to activate. All fallback paths are functional and verified.

---

## What Was Built

### 1. Browser-Use Adapter (Real Autonomous Browser)
- **File**: `services/browser-worker/src/autoqa_browser/browser_use_adapter.py`
- Lazy imports — no top-level `browser_use` dependency
- Multi-provider credential detection: `AUTOQA_LLM_API_KEY`, `GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`
- Provider routing: google, openai, anthropic
- Version detection via `importlib.metadata`
- Prompt injection defense in task prompt
- Origin allowlist enforcement (`AUTOQA_ALLOWED_ORIGINS`)
- Returns `BLOCKED_BY_MODEL_CREDENTIAL` when no API key — never fabricates success
- No CSS selectors or `data-testid` leaked into LLM prompt

### 2. OpenHands Adapter (Real Code Agent)
- **File**: `services/patch-worker/src/autoqa_patch/openhands_adapter.py`
- SDK → ACP JSON-RPC → CLI fallback chain
- `WorkspaceManager` with sandbox path validation, command allowlist, patch diff validation
- `openhands_models.py` with `OpenHandsExecutionMeta` tracking engine, platform, real model invocation
- Diagnosis and patch prompts do NOT include predetermined patch code
- Returns `BLOCKED_BY_INSTALLATION` when OpenHands not installed
- Patch diff validation: forbidden paths, max changed files, max changed lines
- Execution metadata recorded for transparency

### 3. Second Independent Defect Scenario (Cart Quantity)
- **File**: `fixtures/demo-app/src/lib/cart-utils.ts`
- Buggy version: `calculateCartSubtotal` ignores quantity (sums `priceVnd` only)
- Fixed version: `calculateCartSubtotal` correctly multiplies `priceVnd * quantity`
- Checkout page updated with quantity increase/decrease buttons
- Unit tests: `fixtures/demo-app/src/lib/cart-utils.test.ts`
- Separate module from `pricing.ts` — no coupling between coupon and cart logic

### 4. Generalized Fault Localizer
- **File**: `services/fault-localizer/src/autoqa_fault_localizer/fake_localizer.py`
- Dynamic keyword extraction from `BugHypothesis.summary` + `symptom_description`
- Detects both `calculateDiscount` and `calculateCartSubtotal` symbols
- Pattern matching for fixed-amount assignment and missing quantity multiplication
- No hardcoded file paths — all candidates discovered via AST/pattern signals

### 5. Fixture Restoration
- **File**: `scripts/restore_fixture.py`
- Modes: `coupon-buggy`, `quantity-buggy`, `clean`
- Aliases: `buggy` → `coupon-buggy`, `fixed` → `clean` (backward compatible)
- Restores both `pricing.ts` and `cart-utils.ts` independently

### 6. Generalization Benchmark
- **Manifest**: `benchmarks/mvp/benchmark_manifest.json`
  - 2 scenarios: `coupon-discount`, `cart-quantity`
  - Each with metadata, reset command, success criteria, ground-truth source (scoring only)
- **Runner**: `scripts/run_mvp_benchmark.py`
  - Mode selection: `--mode fallback|credentialed`
  - Scenario filter: `--scenario`
  - Resets fixtures, runs demo, collects metrics, saves report

### 7. Demo Orchestration
- **File**: `services/orchestrator/src/autoqa_orchestrator/human_web_demo.py`
- CLI args: `--scenario coupon-buggy|quantity-buggy`, `--mode fallback|credentialed`
- Scenario-aware fixture restoration and business invariants
- Execution metadata in saved manifest: scenario, mode, browser engine, model provider, code agent engine, real model invoked, fallback used

### 8. One-Command Demo Scripts
- `scripts/final-demo.ps1` (Windows) and `scripts/final-demo.sh` (Linux/Mac)
- Auto-detect credentials, restore fixtures, run demo, print execution metadata and final status

### 9. Makefile Targets
- `make final-demo-fallback` — deterministic Playwright demo
- `make final-demo-credentialed` — real browser-use + OpenHands
- `make final-demo` — auto-detect mode
- `make mvp-benchmark` — run generalization benchmark
- `make credentialed-tests` — run credentialed test suite

### 10. Dashboard
- Scenario selector (coupon-buggy / quantity-buggy)
- Mode selector (fallback / credentialed)
- Execution metadata panel: browser engine, code agent, model provider, real model invoked
- Status badge: `HACKATHON_MVP_BLOCKED_BY_CREDENTIAL` when no real model

### 11. Credentialed Tests
- `tests/credentialed/test_browser_use_real.py` — real browser-use session
- `tests/credentialed/test_openhands_real.py` — real OpenHands diagnosis + patch
- Report `NOT_EXECUTED_MISSING_CREDENTIAL` when credentials absent (never pass or skip)
- Excluded from standard test suite via `norecursedirs`

---

## Test Results

```
154 passed, 0 failed, 0 skipped (35.04s)
20 architecture tests passed (0.19s)
```

### New Test Files
- `tests/unit/test_browser_use_adapter.py` — 16 tests
- `tests/unit/test_openhands_adapter.py` — 17 tests
- `tests/unit/test_second_defect.py` — 14 tests
- `tests/unit/test_benchmark.py` — 18 tests
- `tests/credentialed/test_browser_use_real.py` — 2 tests (credential-gated)
- `tests/credentialed/test_openhands_real.py` — 2 tests (credential-gated)

---

## How to Enable Real Model Execution

### Browser-use (isolated Python 3.12 venv)

```powershell
uv venv .venv-browser-use --python 3.12
uv pip install --python .venv-browser-use browser-use
.venv-browser-use\Scripts\browser-use.exe install
.venv-browser-use\Scripts\browser-use.exe doctor
```

Set one of the credential models:

```powershell
$env:AUTOQA_LLM_API_KEY="your-key"
$env:AUTOQA_LLM_PROVIDER="google"  # or openai, anthropic
$env:AUTOQA_LLM_MODEL="gemini-2.0-flash"
```

### OpenHands (WSL2 on Windows)

```bash
# Inside WSL2
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install openhands --python 3.12
```

```powershell
# From PowerShell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --version'
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands acp --help'
```

OpenHands requires `LLM_API_KEY`, `LLM_MODEL`, and optionally `LLM_BASE_URL` with `--override-with-envs`, or `openhands login` for OpenHands Cloud. `OPENHANDS_API_KEY` alone is not sufficient.

```powershell
$env:LLM_API_KEY="your-key"
$env:LLM_MODEL="gemini/gemini-2.0-flash"
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --headless --yolo --override-with-envs -t "Fix bug"'
```

### Run credentialed demo and tests

```powershell
make final-demo-credentialed
make credentialed-tests
```

---

## Graphify Status

Graphify is installed as the PyPI package `graphifyy`; the CLI command is `graphify`.

```powershell
uv tool install graphifyy
graphify --version       # graphify 0.9.25
graphify --help
graphify install --project
graphify devin install
```

A code-only graph was generated for this repository:

```powershell
graphify extract . --code-only
graphify cluster-only .
```

Generated artifacts:

- `graphify-out/graph.json` (1555 nodes, 2589 edges, 153 communities)
- `graphify-out/GRAPH_REPORT.md`
- `graphify-out/graph.html`
- `graphify-out/.graphify_analysis.json`
- `.claude/skills/graphify/` and `.claude/settings.json` from `graphify install --project`
- `~/.config/devin/skills/graphify/SKILL.md` from `graphify devin install`

---

## Architecture Integrity

- No external runtime imported at module level (lazy imports only)
- `CodeAgentPort` protocol enforced — `OpenHandsAdapter` is `isinstance` checked
- `BrowserAgentPort` protocol enforced — `BrowserUseAdapter` is `isinstance` checked
- No secrets in source code
- No hardcoded patch code in LLM prompts
- No fabricated success — all blocked states return explicit `BLOCKED_BY_*` stop reasons
