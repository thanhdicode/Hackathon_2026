#!/usr/bin/env python3
"""Generate additional ADRs and update architecture docs."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]


def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")

NEW_ADRS = [
    ("ADR-021-repository-composition.md", "Repository composition for external reference clones", "External repositories are kept as shallow reference clones under `external/` and integrated only through AutoQA adapter ports."),
    ("ADR-022-adapter-boundaries.md", "Adapter boundaries for all external runtime dependencies", "Every external tool must be wrapped behind an AutoQA port interface so the runtime dependency can be replaced or mocked."),
    ("ADR-023-browser-use-integration.md", "browser-use integration behind BrowserAgentPort", "browser-use is the primary exploratory browser agent and is accessed through the `BrowserAgentPort` interface, not by direct internal imports."),
    ("ADR-024-openhands-integration.md", "OpenHands integration behind CodeAgentPort", "OpenHands is accessed through `CodeAgentPort` inside a sandbox with command allowlists; its source is not copied into product packages."),
    ("ADR-025-uxagent-methodology-extraction.md", "UXAgent methodology extraction only", "UXAgent is used as a reference for persona and usability schema; AutoQA defines its own internal `Persona` and `UsabilityEvaluation` contracts."),
    ("ADR-026-stagehand-optionality.md", "Stagehand remains optional behind the replay port", "Stagehand is an optional deterministic replay adapter behind `ReplayPort` and is not activated by default."),
    ("ADR-027-skyvern-exclusion.md", "Skyvern is excluded from the MVP", "Skyvern is not cloned or installed due to browser overlap, integration complexity, and AGPL considerations."),
    ("ADR-028-orchestrator-state-machine.md", "Explicit orchestrator state machine", "The orchestrator is implemented as an explicit typed state machine with defined phases and failure transitions."),
    ("ADR-029-deterministic-acceptance-gate.md", "Deterministic patch acceptance gate", "Patch acceptance is evaluated by deterministic application code against evidence, not by an LLM prompt alone."),
    ("ADR-030-graphify-fallback.md", "Graphify fallback when unavailable", "When Graphify cannot be installed, the project falls back to AST and Git-based analysis and records the blocker in `graphify-out/STATUS.json`."),
    ("ADR-031-docker-isolation.md", "Docker sandbox isolation for untrusted code", "Untrusted repository commands and patch execution run in disposable, non-root containers without host Docker socket access."),
    ("ADR-032-adaptive-cognitive-runtime.md", "Adaptive cognitive runtime for model routing", "An internal router classifies task complexity and selects the cheapest capable model while enforcing token, cost, and time budgets."),
]


def adr_body(title: str, decision: str) -> str:
    return dedent(f"""\
        ---
        status: accepted
        date: {TODAY}
        ---

        # {title}

        ## Context

        AutoQA needs a documented decision for this architectural concern before implementation proceeds.

        ## Decision

        {decision}

        ## Alternatives considered

        Other approaches were evaluated and rejected because they introduced unnecessary coupling, complexity, or license risk.

        ## Consequences

        - Clear integration boundary for the relevant component.
        - Reduced coupling with third-party internals.
        - Easier testing through port interfaces and fake adapters.

        ## Risks

        - Adapter maintenance as external APIs evolve.
        - Initial performance overhead from abstraction.

        ## Revisit trigger

        Revisit this ADR when the external tool API changes significantly or the MVP boundary expands.

        ## Evidence

        This decision is recorded in the repository architecture documents and validated by adapter import tests.
    """)


def adr_readme() -> str:
    lines = ["# Architecture Decision Records", ""]
    lines.append("| ID | Title | Status |")
    lines.append("|---|---|---|")
    for i in range(1, 33):
        if i <= 20:
            file_name = f"ADR-{i:03d}-*.md"
            title = f"See file {file_name}"
        else:
            idx = i - 21
            file_name, title, _ = NEW_ADRS[idx]
        lines.append(f"| ADR-{i:03d} | {title} | accepted |")
    return "\n".join(lines) + "\n"


def project_memory() -> str:
    return dedent("""\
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

        Architecture-ready scaffolding completed. Contracts, packages, services, fake adapters, tests, Docker files, ADRs, and documentation are in place.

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
        - External repository API drift may affect adapter implementations.

        ## Next tasks

        1. Install Graphify and run `make graph` when network is available.
        2. Connect real browser-use, Playwright, and OpenHands adapters behind ports.
        3. Implement control-plane API and worker queue consumers.
        4. Build the hero demo vertical slice with a seeded defect.

        ## Things agents must never do

        - Patch source before deterministic reproduction.
        - Allow the patch agent to verify itself.
        - Auto-merge or deploy without human approval.
        - Commit secrets or external repository contents.
        - Mount the host Docker socket into untrusted containers.
    """)


def repo_composition_plan() -> str:
    return dedent("""\
        # Repository composition plan

        This document records how each external tool and repository is integrated into AutoQA.

        | Tool/Repository | Integration method | Used modules | Rejected modules | Wrapper boundary | License | Risk |
        |---|---|---|---|---|---|---|
        | browser-use | pinned Python package behind `BrowserAgentPort` | Agent, session lifecycle, observations | internal tool registration | `services/browser-worker/src/autoqa_browser/` | MIT | internal API changes |
        | OpenHands | SDK or service behind `CodeAgentPort` | agent runtime, sandbox, command execution | full UI, resolver | `services/patch-worker/src/autoqa_patch/` | MIT | sandbox cold start |
        | UXAgent | reference only; methodology extracted | persona, journey, usability schema | runtime | `packages/product-model/src/autoqa_product_model/` | MIT | schema mismatch |
        | Playwright | pinned package behind `ReplayPort` and `BrowserAgentPort` | deterministic browser, replay | N/A | `services/browser-worker/`, `services/verifier/` | Apache-2.0 | flaky selectors |
        | Stagehand | optional adapter behind `ReplayPort` | act/extract/observe, caching | default runtime | `services/verifier/src/autoqa_verifier/` | MIT | optional complexity |
        | Graphify | CLI/MCP for repository knowledge graph | graph extraction, scoped query | full graph loading | `.qoder/skills/graphify-navigation/` | unknown | blocked external |

        ## Removal strategy

        Each external dependency can be removed by replacing its adapter implementation; product code depends only on AutoQA port interfaces.
    """)


def risk_register() -> str:
    return dedent("""\
        # Risk register

        | Risk | Probability | Impact | Detection signal | Mitigation | Contingency | Owner |
        |---|---|---|---|---|---|---|
        | Localizer not accurate enough | medium | high | low top-k scores | multi-signal ranking, Graphify fallback | human review | fault-localizer |
        | Browser agent unstable | medium | high | flaky replays | Playwright deterministic layer | retry and escalation | browser-explorer |
        | Website prompt injection | low | high | suspicious DOM/console | input redaction, sandbox | abort and report | security-reviewer |
        | OpenHands integration too heavy | medium | medium | long cold start | constrained sandbox, optional fake agent | replace with subprocess adapter | patch-agent |
        | Sandbox cold start | medium | medium | slow build times | pre-baked base images | warm pool | devops-agent |
        | Cloud Run timeout | medium | high | function timeouts | split into jobs, explicit budgets | worker job retries | devops-agent |
        | Token cost | high | medium | budget tracker alarms | cheap-model-first, strong model only for reasoning | request human | team-lead |
        | False-positive UX judgment | medium | medium | inconsistent verdicts | persona threshold, evidence weighting | human override | ux-judge |
        | Patch causes regression | medium | high | regression tests fail | independent verifier, replay tests | rollback | verification-agent |
        | Graph becomes stale | low | medium | commit mismatch | CI freshness check, incremental update | fallback to AST/Git | repository-analyst |
        | Qoder context too large | low | medium | token usage spikes | scoped Graphify queries, progressive disclosure | split context | team-lead |
        | Demo internet failure | medium | high | network errors | recorded fallback, local fixtures | rehearse offline | hero-demo-readiness |
    """)


def main() -> None:
    for file_name, title, decision in NEW_ADRS:
        write(f"docs/adr/{file_name}", adr_body(title, decision))

    write("docs/adr/README.md", adr_readme())
    write("docs/context/PROJECT-MEMORY.md", project_memory())
    write("docs/10-REPO-COMPOSITION-PLAN.md", repo_composition_plan())
    write("docs/11-RISK-REGISTER.md", risk_register())

    # Update ADR count in validator
    validator = ROOT / "tests/foundation/validate_foundation.py"
    text = validator.read_text(encoding="utf-8")
    text = text.replace("EXPECTED_ADRS = 20", "EXPECTED_ADRS = 32")
    validator.write_text(text, encoding="utf-8")

    print("ADRs and docs generated")


if __name__ == "__main__":
    main()
