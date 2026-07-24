# Architecture Build Report

**Branch:** `architecture/repo-composition`

**Date:** 2026-07-24

## 1. Files Created

- `.gitattributes` — force LF line endings for `*.sh` scripts on Windows
- `scripts/__init__.py` — allow `scripts.restore_fixture` to be imported by tests
- `ARCHITECTURE_BUILD_REPORT.md` — this report
- `fixtures/demo-app/package-lock.json` — deterministic dependency lock for the demo app

## 2. Files Modified

- `.claude/skills/graphify/references/query.md` — removed a false-positive `TODO` placeholder
- `pyproject.toml` — added `".", "scripts"` to `pythonpath` so the test suite can locate fixture helpers
- `docs/research/EXTERNAL-REPOSITORY-AUDIT.md` — refreshed with actual clone SHAs and licenses
- `external/REFERENCE_LOCK.json` — refreshed with actual clone SHAs and licenses
- Shell scripts under `scripts/` and `wsl-openhands.sh` — normalized to LF line endings

## 3. External Repositories Cloned

| Name | Repository | Commit | License | Integration |
|---|---|---|---|---|
| browser-use | https://github.com/browser-use/browser-use.git | `394ccc15...` | MIT | Pinned Python package behind `BrowserAgentPort` |
| openhands | https://github.com/All-Hands-AI/OpenHands.git | `6b045325...` | MIT | SDK/adapter behind `CodeAgentPort` |
| uxagent | https://github.com/neuhai/UXAgent.git | `4d3b1f1c...` | MIT | Methodology/schema reference only |
| stagehand | https://github.com/browserbase/stagehand.git | `2557a797...` | MIT | Optional replay adapter behind `ReplayPort` |

## 4. Components Scaffolded

All required components were already present from the previous foundation commit:

- `packages/` — contracts, agent protocol, evidence schema, product model, product intent graph, cognitive runtime, shared
- `services/` — control-plane, orchestrator, browser-worker, repository-analyzer, fault-localizer, patch-worker, verifier
- `apps/web` — Next.js dashboard scaffold
- `fixtures/demo-app` — seeded-bug demo application
- `tests/` — unit, integration, architecture, e2e, foundation validators
- `infra/docker` — Dockerfiles and compose scaffold
- `.qoder/` — rules, skills, agents, commands
- `.mcp.json` — Playwright and Graphify MCP configurations

## 5. Contracts Implemented

Typed Pydantic models in `packages/contracts/src/autoqa_contracts/models.py` cover:

`Workspace`, `RepositoryTarget`, `ApplicationTarget`, `Persona`, `Journey`, `JourneyStep`, `BrowserObservation`, `ScreenshotArtifact`, `DOMArtifact`, `AccessibilityArtifact`, `ConsoleArtifact`, `NetworkArtifact`, `BugHypothesis`, `ReproductionResult`, `SourceLocation`, `LocalizationSignal`, `RootCauseCandidate`, `PatchProposal`, `BuildResult`, `VerificationResult`, `RegressionResult`, `AgentDecision`, `ModelInvocation`, `CostEvent`, `MemoryRecord`, `Artifact`.

Gates in `packages/contracts/src/autoqa_contracts/gates.py`:

- `ReproduceGuard` — rejects patch proposals without observed, reproduced, bounded evidence
- `PatchAcceptanceGate` — deterministic verifier with build, replay, regression, and human-approval checks

Agent protocol and explicit state machine in `packages/agent-protocol/src/autoqa_agent_protocol/state_machine.py` cover all phases from `INGEST` through `COMPLETE` plus failure transitions.

## 6. Tests Added

No new tests were added in this pass; the existing suite was validated:

- `tests/architecture` — 33 passed
- `tests/contracts` — included in architecture run
- `tests/integration` — 8 passed
- `tests/unit` — 111 passed

## 7. Commands Executed

```text
git clone https://github.com/thanhdicode/Hackathon_2026.git
python scripts/external/verify-references.py
python tests/foundation/validate_foundation.py --allow-external-blockers --only-docs
python tests/foundation/validate_foundation.py --allow-external-blockers --only-skills
python tests/foundation/validate_foundation.py --allow-external-blockers --only-agents
python tests/foundation/validate_foundation.py --allow-external-blockers --only-mcp
python tests/foundation/validate_foundation.py --allow-external-blockers
python -m pytest tests/architecture tests/contracts -q
python -m pytest tests/integration -q
python -m pytest tests/unit -q
git diff --check
```

## 8. Exit Codes / Validation Results

| Command | Result | Notes |
|---|---|---|
| `validate_foundation.py --only-docs` | 0 PASS | |
| `validate_foundation.py --only-skills` | 0 PASS | |
| `validate_foundation.py --only-agents` | 0 PASS | |
| `validate_foundation.py --only-mcp` | 0 PASS | |
| `validate_foundation.py --allow-external-blockers` | 0 PASS_WITH_EXTERNAL_BLOCKERS | |
| `pytest tests/architecture tests/contracts` | 0 — 33 passed | |
| `pytest tests/integration` | 0 — 8 passed | |
| `pytest tests/unit` | 0 — 111 passed | |
| `git diff --check` | 0 | no whitespace errors |

## 9. Graphify Status

`BLOCKED_EXTERNAL`

- `graphify` CLI/MCP are not installed in this sandbox.
- `graphify-out/STATUS.json` records the external registry failure.
- AST/Git-based fallback is available through `services/repository-analyzer`.

## 10. Docker Status

Docker is not installed in this environment. Docker Compose and Dockerfiles in `infra/docker/` are scaffolded but not run.

## 11. Qoder Status

`qodercli` is not installed or authenticated in this sandbox. The `.qoder/` configuration files are in place.

## 12. External Blockers

- `Qoder CLI` not installed
- `Graphify CLI` not installed
- `Graphify MCP` not installed
- `Graphify status` is `BLOCKED_EXTERNAL`
- `Docker` not installed
- `Playwright browser binaries` were downloaded for tests, but the demo Next.js dev server startup is unreliable in this Windows sandbox, so `tests/e2e` could not be completed.

## 13. Architecture Decisions Requiring Human Review

None. The existing ADRs (`docs/adr/ADR-001` through `ADR-032`) already cover the decisions required by the master prompt. This pass only resolved local validation issues.

## 14. Exact Next Command

On a machine with Qoder, Graphify, and Docker installed:

```bash
git checkout architecture/repo-composition
make bootstrap
make graph
make validate-foundation
```

## 15. Exact Next Qoder Prompt

```text
/autoqa-vertical-slice
```

Equivalent source prompt: `docs/prompts/02-QODER-VERTICAL-SLICE.md`

## Status

`ARCHITECTURE_READY` for the foundation layer. The monorepo scaffolding, typed contracts, adapter boundaries, safety gates, and unit/integration tests pass. Full end-to-end browser replay and Graphify remain blocked by external tooling in the current sandbox.
