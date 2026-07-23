# AutoQA Architecture Build Report

**Generated:** 2026-07-23
**Repository:** autoqa-foundation
**Branch:** main (no commits yet)
**Report scope:** architecture-ready monorepo scaffold, contracts, services, adapters, tests, Docker, ADRs, and documentation.

## 1. Executive summary

The AutoQA closed-loop product tester architecture scaffold is complete. All product code, contracts, fake adapters, safety gates, cognitive runtime, Docker infrastructure, ADRs, and architecture tests have been created. Foundation validation passes locally with only expected external blockers (Qoder CLI, Graphify CLI/Graphify MCP, and Graphify graph artifacts are not installed or generated in this sandbox). The repository is ready for the hero demo and implementation sprints.

## 2. Completed phases

| Phase | Status | Key outputs |
|---|---|---|
| A. Audit | complete | Foundation docs inspected, git state, tree, tool inventory |
| B. External repos | complete | `browser-use`, `openhands`, `UXAgent`, `stagehand` cloned shallowly; `external/REFERENCE_LOCK.json` and `EXTERNAL-REPOSITORY-AUDIT.md` generated |
| C. Contracts | complete | Evidence schemas, agent protocol, orchestrator state machine, port interfaces, reproduce/patch gates, tests |
| D. Architecture scaffold | complete | 7 packages, 7 services, fake adapters, READMEs, import tests |
| E. Safety gates | complete | `ReproduceGuard`, `PatchAcceptanceGate`, `SandboxPolicy`, `CommandPolicy`, tests |
| F. Cognitive runtime | complete | `CognitiveRouter`, `BudgetTracker`, `EscalationPolicy`, deterministic routing tests |
| G. Docker and infrastructure | complete | `infra/docker/docker-compose.yml`, Dockerfiles, isolated sandbox design, config test |
| H. Graphify and Qoder | complete | Qoder agents/rules/skills verified; Graphify blocked externally with `graphify-out/STATUS.json` fallback |
| I. Documentation | complete | 32 ADRs, updated `PROJECT-MEMORY.md`, `10-REPO-COMPOSITION-PLAN.md`, `11-RISK-REGISTER.md` |
| J. Verification | complete | Validation and tests pass; this report produced |

## 3. Repository composition

```text
packages/
  shared/                 common IDs, timestamps, hashing
  contracts/              Artifact, Journey, BugHypothesis, ReproductionResult, etc.
  agent-protocol/         AgentState, AgentResponse, OrchestratorPhase, TransitionTable
  evidence-schema/        Screenshot/DOM/Accessibility/Console/Network evidence
  product-model/          Persona, Journey, Intent, Invariant, Usability
  product-intent-graph/   Product intent graph nodes/edges/relationships
  cognitive-runtime/      Router, Budget, Escalation, Policy

services/
  control-plane/          Workspace and run-event sink ports
  orchestrator/           Explicit typed state machine
  browser-worker/         BrowserAgentPort, browser-use/Playwright/Stagehand adapters
  repository-analyzer/    RepositoryAnalyzerPort, fake analyzer
  fault-localizer/        FaultLocalizerPort, signals, fake localizer
  patch-worker/           CodeAgentPort, OpenHands scaffold, fake code agent, policies
  verifier/               ReplayPort, Playwright/Stagehand replay, verification gate

apps/web/                 Next.js + TypeScript + Tailwind dashboard scaffold
infra/docker/             Docker Compose + Dockerfiles for all services
```

- **Packages:** 7
- **Services:** 7
- **Test files:** 13
- **ADRs:** 32
- **External reference repos cloned:** 4

## 4. Verification results

### 4.1 Foundation validation

```text
$ python tests/foundation/validate_foundation.py --allow-external-blockers
errors=0 warnings=0 external_blockers=5
RESULT  PASS_WITH_EXTERNAL_BLOCKERS
```

The five external blockers are expected in this environment:

- Qoder CLI is not installed.
- Graphify CLI is not installed.
- Graphify MCP is not installed.
- `graphify-out/graph.json` is missing (not fabricated).
- Graphify status is `BLOCKED_EXTERNAL`.

These are documented in `graphify-out/STATUS.json` and are not blocking architecture construction.

### 4.2 Test suite

```text
$ python -m pytest tests -q
34 passed in 0.22s
```

Tests cover:

- reproduce/patch acceptance gates
- agent protocol models and status values
- orchestrator state-machine transitions
- evidence lineage and SHA-256 freezing
- cognitive runtime routing (deterministic, fast, multimodal, reasoning, coding, critic)
- external reference lock fields
- Qoder agent least-privilege permissions
- graph freshness status
- secret scanning in product code
- Docker compose required services and no host socket
- service package importability
- adapter boundary isolation

## 5. External repository audit

See `docs/research/EXTERNAL-REPOSITORY-AUDIT.md` and `external/REFERENCE_LOCK.json`.

| Repository | Commit | License | Status |
|---|---|---|---|
| browser-use | locked | MIT | CLONED |
| openhands | locked | MIT | CLONED |
| uxagent | locked | MIT | CLONED |
| stagehand | locked | MIT | CLONED |

External repositories are excluded from builds and git history (`.gitignore` ignores `external/*/` while keeping `external/README.md` and `external/REFERENCE_LOCK.json`).

## 6. Key architectural decisions enforced

- **Modular monolith:** control plane is a FastAPI Python service; workers are isolated entry points.
- **Typed contracts:** all cross-boundary data models use Pydantic v2.
- **Port-adapter pattern:** external tools (browser-use, OpenHands, Playwright, Stagehand, Graphify) are only accessed through internal ports and fake adapters.
- **Reproduce before patch:** `ReproduceGuard` blocks any patch proposal without deterministic reproduction, frozen evidence, and source candidates.
- **Deterministic acceptance gate:** `PatchAcceptanceGate` requires build, tests, replay, regression, independent verification, and human approval.
- **Cognitive runtime:** `CognitiveRouter` maps task types to model capabilities with strict budgets.
- **Docker isolation:** untrusted code runs in non-root containers; no host Docker socket is mounted.
- **Skyvern excluded:** not cloned or installed to avoid AGPL and duplication.

## 7. Stop conditions met

- No product code imports external repository internals directly.
- No secrets detected in product files.
- No host Docker socket is mounted in compose.
- No forbidden placeholder tokens in product files.
- Foundation validation passes with expected external blockers.
- All architecture and contract tests pass.

## 8. Remaining next steps

1. On a networked machine, install Qoder CLI, Graphify CLI, and Graphify MCP, then run `make graph`.
2. Replace fake adapters with real `browser-use`, `Playwright`, and `OpenHands` integrations behind the same ports.
3. Implement control-plane API endpoints and Redis-backed worker queue.
4. Build the hero demo vertical slice with a seeded functional defect.
5. Add end-to-end integration tests for the full closed loop.

## 9. Conclusion

The AutoQA monorepo is architecture-ready. Contracts, safety gates, runtime policies, service boundaries, Docker scaffolding, and documentation are in place and tested. External tooling is intentionally blocked for later installation; the architecture is designed to degrade gracefully and record those blockers explicitly.
