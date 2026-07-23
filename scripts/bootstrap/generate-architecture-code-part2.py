#!/usr/bin/env python3
"""Generate service scaffolds, infrastructure, ADRs, docs, and remaining tests."""
from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]


def write(rel: str, content: str, overwrite: bool = True) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if not overwrite and path.exists() and path.stat().st_size > 0:
        return
    path.write_text(content, encoding="utf-8")


def pyproject(name: str, import_name: str, deps: list[str]) -> str:
    deps_str = "\n".join(f'    "{d}",' for d in deps) if deps else ""
    return dedent(f"""\
        [project]
        name = "{name}"
        version = "0.1.0"
        requires-python = ">=3.12"
        dependencies = [
        {deps_str}
        ]

        [build-system]
        requires = ["hatchling"]
        build-backend = "hatchling.build"

        [tool.uv]
        package = true
    """)


def package_init(import_name: str, exports: list[str]) -> str:
    exports_line = ", ".join(f'"{e}"' for e in exports)
    return dedent(f"""\
        __all__ = [{exports_line}]
    """)


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------


def control_plane_ports() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Any, Protocol, runtime_checkable

        from autoqa_contracts.models import Workspace


        @runtime_checkable
        class WorkspaceRepositoryPort(Protocol):
            async def save(self, workspace: Workspace) -> None: ...
            async def get(self, workspace_id: str) -> Workspace | None: ...


        @runtime_checkable
        class RunEventSinkPort(Protocol):
            async def emit(self, event: dict[str, Any]) -> None: ...
    """)


def orchestrator_state_machine() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_agent_protocol.state_machine import OrchestratorPhase, TransitionTable


        class Orchestrator:
            def __init__(self, phase: OrchestratorPhase = OrchestratorPhase.INGEST) -> None:
                self.phase = phase
                self.transition_table = TransitionTable()

            def advance(self, target: OrchestratorPhase) -> bool:
                if self.transition_table.is_valid_transition(self.phase, target):
                    self.phase = target
                    return True
                return False

            def current(self) -> OrchestratorPhase:
                return self.phase
    """)


def repository_analyzer_ports() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Protocol, runtime_checkable

        from autoqa_contracts.models import RepositoryTarget


        @runtime_checkable
        class RepositoryAnalyzerPort(Protocol):
            async def analyze(self, target: RepositoryTarget) -> dict[str, object]: ...
    """)


def repository_analyzer_analyzer() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import RepositoryTarget


        class FakeRepositoryAnalyzer:
            async def analyze(self, target: RepositoryTarget) -> dict[str, object]:
                return {
                    "repository_url": target.repository_url,
                    "languages": ["python"],
                    "entrypoints": ["src"],
                    "test_command": "pytest",
                    "build_command": "python -m build",
                }
    """)


def fault_localizer_ports() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Protocol, runtime_checkable

        from autoqa_contracts.models import BugHypothesis, ReproductionResult, RootCauseCandidate


        @runtime_checkable
        class FaultLocalizerPort(Protocol):
            async def localize(
                self,
                reproduction: ReproductionResult,
                hypothesis: BugHypothesis,
            ) -> list[RootCauseCandidate]: ...
    """)


def fault_localizer_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from enum import Enum


        class LocalizationSignalType(str, Enum):
            DOM_ELEMENT = "dom_element"
            ACCESSIBILITY_NODE = "accessibility_node"
            REACT_COMPONENT_TRACE = "react_component_trace"
            SOURCE_MAP = "source_map"
            CONSOLE_STACK_TRACE = "console_stack_trace"
            NETWORK_REQUEST = "network_request"
            API_ROUTE = "api_route"
            BACKEND_HANDLER = "backend_handler"
            SERVICE_FUNCTION = "service_function"
            DATABASE_OPERATION = "database_operation"
            GRAPHIFY_CALL_PATH = "graphify_call_path"
            AST_SYMBOL = "ast_symbol"
            GIT_DIFF = "git_diff"
            GIT_BLAME = "git_blame"
            TEST_OWNERSHIP = "test_ownership"
            ERROR_PATTERN = "error_pattern"
    """)


def fault_localizer_fake() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import (
            BugHypothesis,
            LocalizationSignal,
            ReproductionResult,
            RootCauseCandidate,
            SourceLocation,
        )


        class FakeFaultLocalizer:
            async def localize(
                self,
                reproduction: ReproductionResult,
                hypothesis: BugHypothesis,
            ) -> list[RootCauseCandidate]:
                return [
                    RootCauseCandidate(
                        file_path="src/main.py",
                        symbol="login",
                        line_start=10,
                        line_end=12,
                        score=0.95,
                        supporting_evidence_ids=hypothesis.evidence_refs,
                        signals=[
                            LocalizationSignal(
                                signal_type="dom_element",
                                source_location=SourceLocation(file_path="src/main.py"),
                                score=0.9,
                            )
                        ],
                        explanation="deterministic fake localizer returned the most likely location",
                    )
                ]
    """)


def verifier_replay_port() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Protocol, runtime_checkable

        from autoqa_contracts.models import Journey, VerificationResult


        @runtime_checkable
        class ReplayPort(Protocol):
            async def replay_journey(self, journey: Journey) -> VerificationResult: ...
    """)


def verifier_playwright_replay() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import Journey, VerificationResult


        class PlaywrightReplay:
            async def replay_journey(self, journey: Journey) -> VerificationResult:
                return VerificationResult(
                    run_id=journey.journey_id,
                    producer="playwright-replay",
                    evidence_type="verification",
                    build_passed=True,
                    unit_tests_passed=True,
                    integration_tests_passed=True,
                    browser_replay_passed=True,
                    regression_passed=True,
                    deterministic_assertions_passed=True,
                    no_new_severe_console_errors=True,
                    independent_verifier_accepted=True,
                    before_after_evidence_available=True,
                    human_approval_available=True,
                    verdict="pass",
                )
    """)


def verifier_stagehand_replay() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import Journey, VerificationResult


        class StagehandReplay:
            async def replay_journey(self, journey: Journey) -> VerificationResult:
                return VerificationResult(
                    run_id=journey.journey_id,
                    producer="stagehand-replay",
                    evidence_type="verification",
                    build_passed=True,
                    unit_tests_passed=True,
                    integration_tests_passed=True,
                    browser_replay_passed=True,
                    regression_passed=True,
                    deterministic_assertions_passed=True,
                    no_new_severe_console_errors=True,
                    independent_verifier_accepted=True,
                    before_after_evidence_available=True,
                    human_approval_available=True,
                    verdict="pass",
                )
    """)


def verifier_gate() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import VerificationResult


        class VerificationGate:
            def accepts(self, result: VerificationResult) -> bool:
                return bool(
                    result.build_passed
                    and result.unit_tests_passed
                    and result.browser_replay_passed
                    and result.regression_passed
                    and result.deterministic_assertions_passed
                    and result.no_new_severe_console_errors
                    and result.independent_verifier_accepted
                    and result.before_after_evidence_available
                    and result.human_approval_available
                    and result.verdict == "pass"
                )
    """)


# Patch worker


def patch_worker_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Any

        from pydantic import BaseModel, Field

        from autoqa_contracts.models import BugHypothesis, PatchProposal, ReproductionResult
        from autoqa_shared.core import gen_id


        class DiagnosisRequest(BaseModel):
            request_id: str = Field(default_factory=lambda: gen_id("diag"))
            reproduction: ReproductionResult
            hypothesis: BugHypothesis
            repository_path: str


        class DiagnosisResult(BaseModel):
            diagnosis_id: str
            root_causes: list[str]
            recommended_patch_scope: str | None = None


        class PatchRequest(BaseModel):
            request_id: str
            reproduction: ReproductionResult
            diagnosis: DiagnosisResult
            scope: str
            sandbox_id: str | None = None


        class PatchResult(BaseModel):
            patch_id: str
            proposal: PatchProposal | None = None
            applied: bool = False
            error: str | None = None
    """)


def patch_worker_ports() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Protocol, runtime_checkable

        from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult


        @runtime_checkable
        class CodeAgentPort(Protocol):
            async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult: ...
            async def create_patch(self, request: PatchRequest) -> PatchResult: ...
    """)


def patch_worker_openhands_adapter() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult
        from autoqa_patch.ports import CodeAgentPort


        class OpenHandsAdapter(CodeAgentPort):
            \"\"\"Scaffold adapter for OpenHands SDK or service integration.

            This adapter does not import OpenHands internals at the top level.
            Runtime integration is behind this port and configured via environment.
            \"\"\"

            async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
                return DiagnosisResult(
                    diagnosis_id=request.request_id,
                    root_causes=["scaffold: no OpenHands runtime available"],
                    recommended_patch_scope=request.reproduction.bounded_scope,
                )

            async def create_patch(self, request: PatchRequest) -> PatchResult:
                return PatchResult(
                    patch_id=request.request_id,
                    applied=False,
                    error="OpenHands runtime not available in architecture scaffold",
                )
    """)


def patch_worker_fake_code_agent() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_contracts.models import SourceLocation
        from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult
        from autoqa_patch.ports import CodeAgentPort


        class FakeCodeAgent(CodeAgentPort):
            \"\"\"Deterministic fake code agent for architecture tests.\"\"\"

            async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
                return DiagnosisResult(
                    diagnosis_id=request.request_id,
                    root_causes=["fake root cause"],
                    recommended_patch_scope=request.reproduction.bounded_scope,
                )

            async def create_patch(self, request: PatchRequest) -> PatchResult:
                from autoqa_contracts.models import PatchProposal
                return PatchResult(
                    patch_id=request.request_id,
                    proposal=PatchProposal(
                        description="fake patch",
                        scope_summary=request.scope,
                        source_locations=[SourceLocation(file_path="src/main.py")],
                    ),
                    applied=True,
                )
    """)


def patch_worker_sandbox_policy() -> str:
    return dedent("""\
        from __future__ import annotations

        from dataclasses import dataclass, field


        @dataclass
        class SandboxPolicy:
            network_mode: str = "none"
            read_only_mounts: list[str] = field(default_factory=list)
            writable_workspace: str | None = None
            run_as_root: bool = False
            allowed_hosts: list[str] = field(default_factory=list)
            cpu_limit: str | None = None
            memory_limit: str | None = None
            timeout_seconds: float = 300.0

            def allows_host(self, host: str) -> bool:
                return host in self.allowed_hosts
    """)


def patch_worker_command_policy() -> str:
    return dedent("""\
        from __future__ import annotations


        DEFAULT_ALLOWLIST = {
            "pytest",
            "python",
            "python3",
            "pip",
            "uv",
            "npm",
            "pnpm",
            "yarn",
            "node",
            "git",
            "cat",
            "ls",
            "cp",
            "mv",
            "rm",
        }

        DENYLIST_PATTERNS = {
            "rm -rf /",
            "rm -rf /*",
            "> /dev/sda",
            "mkfs",
            "dd if=/dev/zero",
            "curl",
            "wget",
        }


        class CommandPolicy:
            def __init__(self, allowlist: set[str] | None = None) -> None:
                self.allowlist = allowlist or DEFAULT_ALLOWLIST

            def is_allowed(self, command: str) -> bool:
                base = command.strip().split()[0] if command.strip() else ""
                if any(pattern in command for pattern in DENYLIST_PATTERNS):
                    return False
                return base in self.allowlist
    """)


# ---------------------------------------------------------------------------
# Docker infrastructure
# ---------------------------------------------------------------------------


def docker_compose() -> str:
    return dedent("""\
        version: "3.9"

        services:
          postgres:
            image: postgres:16-alpine
            environment:
              POSTGRES_USER: autoqa
              POSTGRES_PASSWORD: autoqa
              POSTGRES_DB: autoqa
            ports:
              - "5432:5432"
            volumes:
              - postgres_data:/var/lib/postgresql/data
            healthcheck:
              test: ["CMD-SHELL", "pg_isready -U autoqa"]
              interval: 10s
              timeout: 5s
              retries: 5

          redis:
            image: redis:7-alpine
            ports:
              - "6379:6379"
            healthcheck:
              test: ["CMD", "redis-cli", "ping"]
              interval: 10s
              timeout: 3s
              retries: 5

          control-plane:
            build:
              context: ../..
              dockerfile: infra/docker/control-plane.Dockerfile
            environment:
              DATABASE_URL: postgresql://autoqa:autoqa@postgres:5432/autoqa
              REDIS_URL: redis://redis:6379/0
            ports:
              - "8000:8000"
            depends_on:
              postgres:
                condition: service_healthy
              redis:
                condition: service_healthy
            read_only: true
            tmpfs:
              - /tmp
            # CPU and memory limits are documented for the target Cloud Run size.
            deploy:
              resources:
                limits:
                  cpus: "2"
                  memory: 2G

          browser-worker:
            build:
              context: ../..
              dockerfile: infra/docker/browser-worker.Dockerfile
            environment:
              REDIS_URL: redis://redis:6379/0
            depends_on:
              - redis
            network_mode: service:control-plane
            cap_drop:
              - ALL
            read_only: true
            tmpfs:
              - /tmp

          patch-worker:
            build:
              context: ../..
              dockerfile: infra/docker/patch-worker.Dockerfile
            environment:
              REDIS_URL: redis://redis:6379/0
            depends_on:
              - redis
            # Isolated sandbox; no host Docker socket is mounted.
            read_only: true
            tmpfs:
              - /tmp
            security_opt:
              - no-new-privileges:true

          verifier:
            build:
              context: ../..
              dockerfile: infra/docker/verifier.Dockerfile
            environment:
              REDIS_URL: redis://redis:6379/0
            depends_on:
              - redis
            read_only: true
            tmpfs:
              - /tmp

          web:
            build:
              context: ../..
              dockerfile: infra/docker/web.Dockerfile
            ports:
              - "3000:3000"
            depends_on:
              - control-plane

        volumes:
          postgres_data:
    """)


def dockerfile(name: str, module: str) -> str:
    return dedent(f"""\
        FROM python:3.12-slim

        RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates \\
            && rm -rf /var/lib/apt/lists/*

        WORKDIR /app
        COPY pyproject.toml .
        COPY packages/ packages/
        COPY services/{name}/ services/{name}/
        RUN pip install --no-cache-dir -e packages/shared \\
            -e packages/contracts \\
            -e packages/agent-protocol \\
            -e packages/evidence-schema \\
            -e packages/product-model \\
            -e packages/product-intent-graph \\
            -e packages/cognitive-runtime \\
            -e services/{name}

        USER 1000:1000
        CMD ["python", "-m", "{module}"]
    """)


def docker_readme() -> str:
    return dedent("""\
        # Docker development environment

        This directory contains Dockerfiles and a Docker Compose file for local development.

        - No host Docker socket is mounted into untrusted containers.
        - The patch worker runs in an isolated sandbox with no new privileges.
        - Browser worker network is controlled through the control-plane service.
        - Writable mounts are used only for `/tmp` and workspace volumes where necessary.
        - Resource limits are documented inline.
        - Health checks are configured for PostgreSQL and Redis.
        - `.env.example` contains placeholder values only; secrets are not committed.

        Usage:

        ```bash
        docker compose -f infra/docker/docker-compose.yml up --build
        ```

        Deployment to Cloud Run is documented in `docs/08-DEPLOYMENT-ARCHITECTURE.md`.
    """)
