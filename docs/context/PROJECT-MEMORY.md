# Project Memory

## Product purpose

AutoQA is a closed-loop product tester that discovers, uses, judges, reproduces, diagnoses, localizes, patches, builds, retests, verifies, and remembers defects in web applications.

## Current architecture

- Modular monolith control plane in Python with FastAPI and Pydantic v2.
- Isolated worker entry points for browser, patch, and verification tasks.
- Typed contracts across packages: `autoqa_contracts`, `autoqa_agent_protocol`, `autoqa_evidence_schema`, `autoqa_product_model`, `autoqa_product_intent_graph`, `autoqa_cognitive_runtime`.
- External tools behind adapter ports: `BrowserAgentPort`, `CodeAgentPort`, `ReplayPort`, `RepositoryAnalyzerPort`, `FaultLocalizerPort`.
- Reproduce-before-patch guard and deterministic patch acceptance gate.
- Docker Compose development environment with isolated sandbox and no host Docker socket.
- Next.js dashboard scaffold under `apps/web`.
- Graphify integration is blocked externally; fallback to AST and Git metadata.

## Current phase

Architecture-ready scaffolding completed and foundation validation now passes locally (with external blockers documented). The four reference repositories were cloned, `REFERENCE_LOCK.json` and `EXTERNAL-REPOSITORY-AUDIT.md` were refreshed, shell script line endings were normalized, and `pyproject.toml` test paths were fixed so `pytest` resolves `scripts.restore_fixture`.

## Active constraints

- Python 3.12+ for control plane and workers; Node.js 22+ only for dashboard and Node-based MCP tools.
- Do not commit `external/` repository contents.
- No production deploy in this phase.
- Human approval required before merge and deploy.

## Key decisions

- Explicit typed state machine over heavy orchestration frameworks.
- browser-use for exploration, Playwright for deterministic replay, Stagehand optional.
- OpenHands behind `CodeAgentPort` with sandbox isolation.
- Skyvern excluded from MVP.

## Known risks

- Graphify not available in current environment; recorded as `BLOCKED_EXTERNAL`.
- Docker, Qoder CLI, and Graphify MCP not installed locally.
- Demo Next.js dev server startup is unreliable in the Windows sandbox, so `tests/e2e` could not be completed here.
- External repository API drift may affect adapter implementations.

## Next tasks

1. On a Linux/OSX/WSL machine with Docker, Qoder CLI, and Graphify installed, run `make bootstrap`, `make graph`, and `make validate-foundation`.
2. Connect real browser-use, Playwright, and OpenHands adapters behind ports.
3. Implement control-plane API and worker queue consumers.
4. Build the hero demo vertical slice with a seeded defect.
5. Run `pytest tests/e2e` and `python -m autoqa_orchestrator.hero_demo` once the demo server starts reliably.

## Things agents must never do

- Patch source before deterministic reproduction.
- Allow the patch agent to verify itself.
- Auto-merge or deploy without human approval.
- Commit secrets or external repository contents.
- Mount the host Docker socket into untrusted containers.
