#!/usr/bin/env python3
"""Generate package-level contracts, schemas, and initial tests."""
from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]


def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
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


def shared_models() -> str:
    return dedent("""\
        from __future__ import annotations

        import hashlib
        import secrets
        import uuid
        from datetime import datetime, timezone
        from typing import Any


        def gen_id(prefix: str = "aq") -> str:
            return f"{prefix}_{secrets.token_urlsafe(12)}"


        def now_utc() -> datetime:
            return datetime.now(timezone.utc)


        def sha256_text(text: str) -> str:
            return hashlib.sha256(text.encode("utf-8")).hexdigest()


        def sha256_bytes(data: bytes) -> str:
            return hashlib.sha256(data).hexdigest()
    """)


def contracts_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from datetime import datetime
        from enum import Enum
        from typing import Any, Literal

        from pydantic import BaseModel, Field

        from autoqa_shared.ids import gen_id, now_utc, sha256_text


        class RedactionStatus(str, Enum):
            NONE = "none"
            PARTIAL = "partial"
            FULL = "full"


        class Artifact(BaseModel):
            artifact_id: str = Field(default_factory=lambda: gen_id("art"))
            run_id: str
            created_at: datetime = Field(default_factory=now_utc)
            producer: str
            evidence_type: str
            storage_uri: str | None = None
            sha256: str | None = None
            redaction_status: RedactionStatus = RedactionStatus.NONE

            def compute_sha256(self, content: str) -> None:
                self.sha256 = sha256_text(content)


        class Workspace(BaseModel):
            workspace_id: str = Field(default_factory=lambda: gen_id("ws"))
            name: str
            repository_url: str
            staging_url: str | None = None
            created_at: datetime = Field(default_factory=now_utc)


        class RepositoryTarget(BaseModel):
            repository_url: str
            commit_sha: str | None = None
            branch: str | None = None
            local_path: str | None = None


        class ApplicationTarget(BaseModel):
            base_url: str
            environment: Literal["local", "staging", "production"] = "staging"


        class Persona(BaseModel):
            persona_id: str = Field(default_factory=lambda: gen_id("persona"))
            name: str
            role: str
            goals: list[str]
            constraints: list[str] = []


        class JourneyStep(BaseModel):
            step_id: str = Field(default_factory=lambda: gen_id("step"))
            description: str
            expected_outcome: str | None = None


        class Journey(BaseModel):
            journey_id: str = Field(default_factory=lambda: gen_id("journey"))
            name: str
            persona_id: str
            steps: list[JourneyStep]
            success_criteria: list[str]


        class BrowserObservation(Artifact):
            evidence_type: str = "browser_observation"
            url: str | None = None
            action: str | None = None


        class ScreenshotArtifact(Artifact):
            evidence_type: str = "screenshot"
            mime_type: str = "image/png"


        class DOMArtifact(Artifact):
            evidence_type: str = "dom_snapshot"
            selector: str | None = None
            element_count: int | None = None


        class AccessibilityArtifact(Artifact):
            evidence_type: str = "accessibility_tree"
            node_count: int | None = None


        class ConsoleArtifact(Artifact):
            evidence_type: str = "console_event"
            level: Literal["log", "warn", "error", "info"] = "log"
            message: str = ""


        class NetworkArtifact(Artifact):
            evidence_type: str = "network_event"
            method: str | None = None
            url: str | None = None
            status_code: int | None = None


        class BugHypothesis(BaseModel):
            hypothesis_id: str = Field(default_factory=lambda: gen_id("hyp"))
            summary: str
            symptom_description: str
            evidence_refs: list[str]
            confidence: float = Field(ge=0.0, le=1.0)


        class ReproductionResult(Artifact):
            evidence_type: str = "reproduction"
            reproduced: bool = False
            deterministic_assertion: str | None = None
            expected_behavior: str | None = None
            bounded_scope: str | None = None
            source_candidate_ids: list[str] = []


        class SourceLocation(BaseModel):
            file_path: str
            symbol: str | None = None
            line_start: int | None = None
            line_end: int | None = None


        class LocalizationSignal(BaseModel):
            signal_type: str
            source_location: SourceLocation | None = None
            score: float = Field(ge=0.0, le=1.0)
            evidence_ref: str | None = None


        class RootCauseCandidate(BaseModel):
            candidate_id: str = Field(default_factory=lambda: gen_id("cand"))
            file_path: str
            symbol: str | None = None
            line_start: int | None = None
            line_end: int | None = None
            score: float = Field(ge=0.0, le=1.0)
            supporting_evidence_ids: list[str]
            signals: list[LocalizationSignal]
            explanation: str


        class PatchProposal(BaseModel):
            patch_id: str = Field(default_factory=lambda: gen_id("patch"))
            description: str
            scope_summary: str
            source_locations: list[SourceLocation]
            before_artifact_id: str | None = None
            after_artifact_id: str | None = None


        class BuildResult(Artifact):
            evidence_type: str = "build"
            passed: bool = False
            command: str | None = None
            stdout: str | None = None
            stderr: str | None = None


        class VerificationResult(Artifact):
            evidence_type: str = "verification"
            build_passed: bool = False
            unit_tests_passed: bool = False
            integration_tests_passed: bool = False
            browser_replay_passed: bool = False
            regression_passed: bool = False
            deterministic_assertions_passed: bool = False
            no_new_severe_console_errors: bool = False
            independent_verifier_accepted: bool = False
            before_after_evidence_available: bool = False
            human_approval_available: bool = False
            verdict: Literal["pass", "fail", "needs_review"] = "fail"


        class RegressionResult(Artifact):
            evidence_type: str = "regression"
            regression_detected: bool = False
            affected_journeys: list[str] = []


        class AgentDecision(BaseModel):
            decision_id: str = Field(default_factory=lambda: gen_id("dec"))
            decision: str
            confidence: float = Field(ge=0.0, le=1.0)
            supporting_evidence_ids: list[str]
            recommended_next_action: str | None = None


        class ModelInvocation(BaseModel):
            invocation_id: str = Field(default_factory=lambda: gen_id("inv"))
            model_name: str
            prompt_tokens: int = 0
            completion_tokens: int = 0
            cost_usd: float = 0.0
            evidence_refs: list[str] = []


        class CostEvent(BaseModel):
            cost_event_id: str = Field(default_factory=lambda: gen_id("cost"))
            category: str
            amount_usd: float = 0.0
            model_invocation_id: str | None = None


        class MemoryRecord(BaseModel):
            memory_id: str = Field(default_factory=lambda: gen_id("mem"))
            category: str
            content: dict[str, Any]
            provenance: list[str]
            expiry: datetime | None = None
            redaction_status: RedactionStatus = RedactionStatus.NONE
    """)


def contracts_gates() -> str:
    return dedent("""\
        from __future__ import annotations

        from dataclasses import dataclass, field

        from autoqa_contracts.models import (
            BuildResult,
            PatchProposal,
            ReproductionResult,
            VerificationResult,
        )


        @dataclass
        class ReproduceGuardResult:
            allowed: bool
            reasons: list[str] = field(default_factory=list)


        class ReproduceGuard:
            def validate(
                self,
                patch: PatchProposal,
                reproduction: ReproductionResult | None,
            ) -> ReproduceGuardResult:
                reasons: list[str] = []
                if reproduction is None:
                    return ReproduceGuardResult(allowed=False, reasons=["no reproduction result provided"])
                if not reproduction.reproduced:
                    reasons.append("symptom was not reproduced")
                if not reproduction.deterministic_assertion:
                    reasons.append("missing deterministic assertion")
                if not reproduction.expected_behavior:
                    reasons.append("expected behavior is not defined")
                if not reproduction.bounded_scope:
                    reasons.append("patch scope is not bounded")
                if not reproduction.source_candidate_ids:
                    reasons.append("no source candidate exists")
                if reproduction.sha256 is None:
                    reasons.append("evidence has not been frozen")
                return ReproduceGuardResult(allowed=len(reasons) == 0, reasons=reasons)


        @dataclass
        class PatchAcceptanceContext:
            original_reproduction: ReproductionResult
            patch: PatchProposal
            build: BuildResult | None = None
            verification: VerificationResult | None = None
            before_artifact_id: str | None = None
            after_artifact_id: str | None = None
            human_approval: bool = False


        class PatchAcceptanceGate:
            def validate(self, ctx: PatchAcceptanceContext) -> ReproduceGuardResult:
                reasons: list[str] = []
                if not ctx.original_reproduction.reproduced:
                    reasons.append("original symptom was not reproduced before patching")
                if not ctx.patch.source_locations:
                    reasons.append("no source changes exist")
                if ctx.build is None or not ctx.build.passed:
                    reasons.append("build did not pass")
                if ctx.verification is None:
                    reasons.append("verification result missing")
                else:
                    v = ctx.verification
                    if not v.unit_tests_passed:
                        reasons.append("unit tests did not pass")
                    if not v.browser_replay_passed:
                        reasons.append("browser replay did not pass")
                    if not v.regression_passed:
                        reasons.append("regression flow did not pass")
                    if not v.deterministic_assertions_passed:
                        reasons.append("deterministic assertions did not pass")
                    if not v.no_new_severe_console_errors:
                        reasons.append("new severe console error detected")
                    if not v.independent_verifier_accepted:
                        reasons.append("independent verifier has not accepted")
                    if not v.before_after_evidence_available:
                        reasons.append("before/after evidence is not available")
                    if not v.human_approval_available:
                        reasons.append("human approval is not available before merge")
                if not ctx.human_approval:
                    reasons.append("human merge approval is missing")
                return ReproduceGuardResult(allowed=len(reasons) == 0, reasons=reasons)
    """)


def agent_protocol_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from datetime import datetime
        from enum import Enum
        from typing import Any, Literal

        from pydantic import BaseModel, Field

        from autoqa_shared.ids import gen_id, now_utc


        class AgentStatus(str, Enum):
            PENDING = "PENDING"
            RUNNING = "RUNNING"
            WAITING_FOR_EVIDENCE = "WAITING_FOR_EVIDENCE"
            WAITING_FOR_HUMAN = "WAITING_FOR_HUMAN"
            SUCCEEDED = "SUCCEEDED"
            FAILED = "FAILED"
            REJECTED = "REJECTED"
            CANCELLED = "CANCELLED"


        class AgentState(BaseModel):
            run_id: str
            workspace_id: str
            current_phase: str
            attempt: int = 0
            budget: dict[str, float] = {}
            inputs: dict[str, Any] = {}
            evidence_ids: list[str] = []
            decision: str | None = None
            confidence: float = Field(ge=0.0, le=1.0, default=0.0)
            next_action: str | None = None
            errors: list[str] = []
            metrics: dict[str, float] = {}
            created_at: datetime = Field(default_factory=now_utc)
            updated_at: datetime = Field(default_factory=now_utc)


        class AgentResponse(BaseModel):
            summary: str
            structured_result: dict[str, Any]
            evidence: list[str]
            confidence: float = Field(ge=0.0, le=1.0)
            limitations: list[str] = []
            recommended_next_action: str | None = None
    """)


def agent_protocol_state_machine() -> str:
    return dedent("""\
        from __future__ import annotations

        from enum import Enum


        class OrchestratorPhase(str, Enum):
            INGEST = "INGEST"
            ANALYZE_REPOSITORY = "ANALYZE_REPOSITORY"
            MODEL_PRODUCT = "MODEL_PRODUCT"
            PLAN_JOURNEY = "PLAN_JOURNEY"
            EXECUTE_BROWSER = "EXECUTE_BROWSER"
            COLLECT_EVIDENCE = "COLLECT_EVIDENCE"
            JUDGE_RESULT = "JUDGE_RESULT"
            REPRODUCE_BUG = "REPRODUCE_BUG"
            LOCALIZE_SOURCE = "LOCALIZE_SOURCE"
            PROPOSE_PATCH = "PROPOSE_PATCH"
            HUMAN_PATCH_APPROVAL = "HUMAN_PATCH_APPROVAL"
            APPLY_PATCH = "APPLY_PATCH"
            BUILD = "BUILD"
            VERIFY = "VERIFY"
            REGRESSION = "REGRESSION"
            HUMAN_MERGE_APPROVAL = "HUMAN_MERGE_APPROVAL"
            REMEMBER = "REMEMBER"
            COMPLETE = "COMPLETE"


        FAILURE_TRANSITIONS = {"RETRY", "ESCALATE_MODEL", "REPLAN", "REQUEST_HUMAN", "REJECT_PATCH", "ROLLBACK", "STOP"}


        _LINEAR = [
            OrchestratorPhase.INGEST,
            OrchestratorPhase.ANALYZE_REPOSITORY,
            OrchestratorPhase.MODEL_PRODUCT,
            OrchestratorPhase.PLAN_JOURNEY,
            OrchestratorPhase.EXECUTE_BROWSER,
            OrchestratorPhase.COLLECT_EVIDENCE,
            OrchestratorPhase.JUDGE_RESULT,
            OrchestratorPhase.REPRODUCE_BUG,
            OrchestratorPhase.LOCALIZE_SOURCE,
            OrchestratorPhase.PROPOSE_PATCH,
            OrchestratorPhase.HUMAN_PATCH_APPROVAL,
            OrchestratorPhase.APPLY_PATCH,
            OrchestratorPhase.BUILD,
            OrchestratorPhase.VERIFY,
            OrchestratorPhase.REGRESSION,
            OrchestratorPhase.HUMAN_MERGE_APPROVAL,
            OrchestratorPhase.REMEMBER,
            OrchestratorPhase.COMPLETE,
        ]


        class TransitionTable:
            def __init__(self) -> None:
                self._forward = {}
                for i in range(len(_LINEAR) - 1):
                    self._forward[_LINEAR[i]] = _LINEAR[i + 1]
                for phase in OrchestratorPhase:
                    if phase not in self._forward:
                        self._forward[phase] = None

            def next_phase(self, phase: OrchestratorPhase) -> OrchestratorPhase | None:
                return self._forward.get(phase)

            def is_valid_transition(self, current: OrchestratorPhase, target: OrchestratorPhase) -> bool:
                if self.next_phase(current) == target:
                    return True
                if target.name in FAILURE_TRANSITIONS:
                    return True
                return False

            def valid_failure_actions(self) -> set[str]:
                return set(FAILURE_TRANSITIONS)
    """)


def evidence_schema_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from typing import Literal

        from pydantic import BaseModel, Field

        from autoqa_contracts.models import Artifact


        class ScreenshotEvidence(Artifact):
            evidence_type: str = "screenshot"


        class DOMEvidence(Artifact):
            evidence_type: str = "dom_snapshot"
            selector: str | None = None
            element_count: int = Field(default=0, ge=0)


        class AccessibilityEvidence(Artifact):
            evidence_type: str = "accessibility_tree"
            node_count: int = Field(default=0, ge=0)


        class ConsoleEvidence(Artifact):
            evidence_type: str = "console_event"
            level: Literal["log", "warn", "error", "info"] = "log"
            message: str = ""


        class NetworkEvidence(Artifact):
            evidence_type: str = "network_event"
            method: str | None = None
            url: str | None = None
            status_code: int | None = None


        class EvidenceEnvelope(BaseModel):
            envelope_id: str
            evidence_refs: list[str]
            provenance: list[str]
    """)


def product_model_persona() -> str:
    return dedent("""\
        from __future__ import annotations

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class Persona(BaseModel):
            persona_id: str = Field(default_factory=lambda: gen_id("persona"))
            name: str
            role: str
            goals: list[str]
            constraints: list[str] = []
            assumptions: list[str] = []


        class PersonaSet(BaseModel):
            set_id: str = Field(default_factory=lambda: gen_id("persona-set"))
            personas: list[Persona]
    """)


def product_model_journey() -> str:
    return dedent("""\
        from __future__ import annotations

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class JourneyStep(BaseModel):
            step_id: str = Field(default_factory=lambda: gen_id("step"))
            description: str
            expected_outcome: str | None = None
            ui_target: str | None = None


        class Journey(BaseModel):
            journey_id: str = Field(default_factory=lambda: gen_id("journey"))
            name: str
            persona_id: str
            steps: list[JourneyStep]
            success_criteria: list[str]
            invariants: list[str] = []
    """)


def product_model_intent() -> str:
    return dedent("""\
        from __future__ import annotations

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class UserGoal(BaseModel):
            goal_id: str = Field(default_factory=lambda: gen_id("goal"))
            statement: str
            priority: str = "medium"


        class Intent(BaseModel):
            intent_id: str = Field(default_factory=lambda: gen_id("intent"))
            name: str
            user_goals: list[UserGoal]
            triggers: list[str] = []
    """)


def product_model_invariant() -> str:
    return dedent("""\
        from __future__ import annotations

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class Invariant(BaseModel):
            invariant_id: str = Field(default_factory=lambda: gen_id("invariant"))
            description: str
            severity: str = "high"
            check_expression: str | None = None
    """)


def product_model_usability() -> str:
    return dedent("""\
        from __future__ import annotations

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class UsabilityMetric(BaseModel):
            metric_id: str = Field(default_factory=lambda: gen_id("metric"))
            name: str
            score: float = Field(ge=0.0, le=1.0)
            evidence_refs: list[str] = []


        class UsabilityEvaluation(BaseModel):
            evaluation_id: str = Field(default_factory=lambda: gen_id("usability"))
            persona_id: str
            journey_id: str
            metrics: list[UsabilityMetric]
            summary: str | None = None
    """)


def product_intent_graph_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from enum import Enum
        from typing import Any

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class NodeType(str, Enum):
            PERSONA = "persona"
            GOAL = "goal"
            INTENT = "intent"
            JOURNEY = "journey"
            STEP = "step"
            INVARIANT = "invariant"
            SCREEN = "screen"
            COMPONENT = "component"
            API = "api"
            SERVICE = "service"


        class Relationship(str, Enum):
            HAS_GOAL = "has_goal"
            HAS_INTENT = "has_intent"
            HAS_JOURNEY = "has_journey"
            HAS_STEP = "has_step"
            REQUIRES = "requires"
            VIOLATES = "violates"
            IMPLEMENTS = "implements"
            CALLS = "calls"


        class Node(BaseModel):
            node_id: str = Field(default_factory=lambda: gen_id("node"))
            node_type: NodeType
            label: str
            payload: dict[str, Any] = {}


        class Edge(BaseModel):
            edge_id: str = Field(default_factory=lambda: gen_id("edge"))
            source_id: str
            target_id: str
            relationship: Relationship
            evidence_refs: list[str] = []


        class ProductIntentGraph(BaseModel):
            graph_id: str = Field(default_factory=lambda: gen_id("pig"))
            nodes: list[Node] = []
            edges: list[Edge] = []

            def add_node(self, node: Node) -> None:
                self.nodes.append(node)

            def add_edge(self, edge: Edge) -> None:
                self.edges.append(edge)

            def subgraph(self, node_type: NodeType) -> list[Node]:
                return [n for n in self.nodes if n.node_type == node_type]
    """)


def cognitive_runtime_models() -> str:
    return dedent("""\
        from __future__ import annotations

        from enum import Enum

        from pydantic import BaseModel, Field

        from autoqa_shared.core import gen_id


        class TaskComplexity(str, Enum):
            LOW = "low"
            MEDIUM = "medium"
            HIGH = "high"
            CRITICAL = "critical"


        class ModelCapability(str, Enum):
            FAST = "fast"
            REASONING = "reasoning"
            CODING = "coding"
            MULTIMODAL = "multimodal"
            DETERMINISTIC = "deterministic"
            CRITIC = "critic"


        class Confidence(BaseModel):
            score: float = Field(ge=0.0, le=1.0)
            explanation: str | None = None
            supporting_evidence_refs: list[str] = []


        class RoutingDecision(BaseModel):
            decision_id: str = Field(default_factory=lambda: gen_id("route"))
            task_type: str
            complexity: TaskComplexity
            selected_model: ModelCapability
            reasoning: str
            token_budget: int = 0
            cost_budget_usd: float = 0.0
            time_budget_seconds: float = 0.0
            fallback_model: ModelCapability | None = None


        class CostEstimate(BaseModel):
            estimate_id: str = Field(default_factory=lambda: gen_id("cost-est"))
            model: str
            input_tokens: int = 0
            output_tokens: int = 0
            estimated_usd: float = 0.0
    """)


def cognitive_runtime_policy() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_cognitive_runtime.models import ModelCapability, TaskComplexity


        class RoutingPolicy:
            def model_for_complexity(self, complexity: TaskComplexity) -> ModelCapability:
                mapping = {
                    TaskComplexity.LOW: ModelCapability.FAST,
                    TaskComplexity.MEDIUM: ModelCapability.REASONING,
                    TaskComplexity.HIGH: ModelCapability.REASONING,
                    TaskComplexity.CRITICAL: ModelCapability.CODING,
                }
                return mapping.get(complexity, ModelCapability.REASONING)

            def task_defaults(self, task_type: str) -> tuple[TaskComplexity, ModelCapability]:
                defaults = {
                    "dom_extraction": (TaskComplexity.LOW, ModelCapability.DETERMINISTIC),
                    "persona_drafting": (TaskComplexity.LOW, ModelCapability.FAST),
                    "visual_ambiguity": (TaskComplexity.MEDIUM, ModelCapability.MULTIMODAL),
                    "fault_localization": (TaskComplexity.HIGH, ModelCapability.REASONING),
                    "patch_creation": (TaskComplexity.HIGH, ModelCapability.CODING),
                    "patch_verification": (TaskComplexity.MEDIUM, ModelCapability.CRITIC),
                    "memory_retrieval": (TaskComplexity.LOW, ModelCapability.FAST),
                }
                return defaults.get(task_type.lower(), (TaskComplexity.MEDIUM, ModelCapability.REASONING))
    """)


def cognitive_runtime_router() -> str:
    return dedent("""\
        from __future__ import annotations

        from autoqa_cognitive_runtime.models import ModelCapability, RoutingDecision, TaskComplexity
        from autoqa_cognitive_runtime.policy import RoutingPolicy


        class CognitiveRouter:
            def __init__(self, policy: RoutingPolicy | None = None) -> None:
                self.policy = policy or RoutingPolicy()

            def classify(self, task_type: str) -> RoutingDecision:
                complexity, capability = self.policy.task_defaults(task_type)
                decision = RoutingDecision(
                    task_type=task_type,
                    complexity=complexity,
                    selected_model=capability,
                    reasoning=f"{task_type} mapped to {complexity.value} complexity and {capability.value} model",
                )
                return decision

            def select_model(self, task_type: str, requested_complexity: TaskComplexity | None = None) -> ModelCapability:
                if requested_complexity:
                    return self.policy.model_for_complexity(requested_complexity)
                return self.classify(task_type).selected_model
    """)


def cognitive_runtime_budget() -> str:
    return dedent("""\
        from __future__ import annotations

        from dataclasses import dataclass, field


        @dataclass
        class BudgetTracker:
            cost_limit_usd: float = 10.0
            token_limit: int = 100_000
            time_limit_seconds: float = 600.0
            spent_usd: float = 0.0
            spent_tokens: int = 0
            spent_seconds: float = 0.0

            def record_invocation(self, cost_usd: float, tokens: int, seconds: float) -> None:
                self.spent_usd += cost_usd
                self.spent_tokens += tokens
                self.spent_seconds += seconds

            def is_exceeded(self) -> bool:
                return (
                    self.spent_usd > self.cost_limit_usd
                    or self.spent_tokens > self.token_limit
                    or self.spent_seconds > self.time_limit_seconds
                )

            def remaining(self) -> dict[str, float]:
                return {
                    "cost_usd": max(0.0, self.cost_limit_usd - self.spent_usd),
                    "tokens": max(0, self.token_limit - self.spent_tokens),
                    "seconds": max(0.0, self.time_limit_seconds - self.spent_seconds),
                }
    """)


def cognitive_runtime_escalation() -> str:
    return dedent("""\
        from __future__ import annotations

        from dataclasses import dataclass, field


        @dataclass
        class EscalationPolicy:
            max_retries: int = 3
            retry_backoff_seconds: float = 2.0
            escalation_model: str = "strong-reasoning"
            trigger_human_after_escalations: int = 2
            failures: list[str] = field(default_factory=list)

            def record_failure(self, reason: str) -> None:
                self.failures.append(reason)

            def should_escalate_model(self) -> bool:
                return len(self.failures) < self.max_retries and len(self.failures) > 0

            def should_request_human(self) -> bool:
                return len(self.failures) >= self.trigger_human_after_escalations
    """)


def _test_reproduce_guard() -> str:
    return dedent("""\
        from autoqa_contracts.gates import ReproduceGuard
        from autoqa_contracts.models import PatchProposal, ReproductionResult, SourceLocation


        def _patch() -> PatchProposal:
            return PatchProposal(
                description="fix login",
                scope_summary="src/auth/login.py",
                source_locations=[SourceLocation(file_path="src/auth/login.py", symbol="login")],
            )

        def test_missing_reproduction_is_rejected() -> None:
            guard = ReproduceGuard()
            result = guard.validate(_patch(), None)
            assert not result.allowed
            assert "no reproduction result provided" in result.reasons

        def test_reproduction_without_assertion_is_rejected() -> None:
            guard = ReproduceGuard()
            repro = ReproductionResult(
                run_id="r1",
                producer="test",
                reproduced=True,
                source_candidate_ids=["c1"],
                bounded_scope="src/auth/login.py",
                expected_behavior="user logs in",
                sha256="abc123",
            )
            result = guard.validate(_patch(), repro)
            assert not result.allowed
            assert any("deterministic" in r for r in result.reasons)

        def test_fully_satisfied_reproduction_is_allowed() -> None:
            guard = ReproduceGuard()
            repro = ReproductionResult(
                run_id="r1",
                producer="test",
                reproduced=True,
                deterministic_assertion="assert login succeeds",
                expected_behavior="user logs in",
                bounded_scope="src/auth/login.py",
                source_candidate_ids=["c1"],
                sha256="abc123",
            )
            result = guard.validate(_patch(), repro)
            assert result.allowed
    """)


def _test_patch_acceptance_gate() -> str:
    return dedent("""\
        from autoqa_contracts.gates import PatchAcceptanceGate, PatchAcceptanceContext
        from autoqa_contracts.models import BuildResult, PatchProposal, ReproductionResult, SourceLocation, VerificationResult


        def _verified_result() -> VerificationResult:
            return VerificationResult(
                run_id="r",
                producer="verifier",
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


        def _build() -> BuildResult:
            return BuildResult(run_id="r", producer="builder", passed=True)


        def _context(human_approval: bool = True) -> PatchAcceptanceContext:
            return PatchAcceptanceContext(
                original_reproduction=ReproductionResult(run_id="r", producer="test", reproduced=True, sha256="abc"),
                patch=PatchProposal(
                    description="fix",
                    scope_summary="scope",
                    source_locations=[SourceLocation(file_path="x.py")],
                ),
                build=_build(),
                verification=_verified_result(),
                human_approval=human_approval,
            )


        def test_missing_human_approval_rejected() -> None:
            result = PatchAcceptanceGate().validate(_context(human_approval=False))
            assert not result.allowed
            assert any("human" in r for r in result.reasons)


        def test_all_conditions_met_accepted() -> None:
            result = PatchAcceptanceGate().validate(_context())
            assert result.allowed
    """)


def _test_agent_protocol() -> str:
    return dedent("""\
        from autoqa_agent_protocol.models import AgentState, AgentResponse, AgentStatus


        def test_status_values() -> None:
            values = {s.value for s in AgentStatus}
            assert values == {
                "PENDING", "RUNNING", "WAITING_FOR_EVIDENCE", "WAITING_FOR_HUMAN",
                "SUCCEEDED", "FAILED", "REJECTED", "CANCELLED",
            }

        def test_state_has_required_fields() -> None:
            state = AgentState(run_id="r1", workspace_id="ws1", current_phase="INGEST")
            assert state.run_id and state.workspace_id and state.current_phase
            assert state.attempt >= 0

        def test_response_structure() -> None:
            resp = AgentResponse(summary="s", structured_result={}, evidence=[], confidence=0.9)
            assert 0.0 <= resp.confidence <= 1.0
    """)


def _test_state_machine() -> str:
    return dedent("""\
        from autoqa_agent_protocol.state_machine import OrchestratorPhase, TransitionTable


        def test_valid_linear_transition() -> None:
            table = TransitionTable()
            assert table.is_valid_transition(
                OrchestratorPhase.INGEST, OrchestratorPhase.ANALYZE_REPOSITORY
            )

        def test_invalid_transition() -> None:
            table = TransitionTable()
            assert not table.is_valid_transition(
                OrchestratorPhase.INGEST, OrchestratorPhase.COMPLETE
            )

        def test_failure_actions_available() -> None:
            table = TransitionTable()
            actions = table.valid_failure_actions()
            assert "RETRY" in actions
            assert "STOP" in actions
    """)


def _test_evidence_lineage() -> str:
    return dedent("""\
        from autoqa_contracts.models import ScreenshotArtifact
        from autoqa_evidence_schema.models import DOMEvidence


        def test_artifact_has_required_fields() -> None:
            a = ScreenshotArtifact(run_id="r1", producer="browser")
            assert a.artifact_id
            assert a.run_id
            assert a.created_at
            assert a.producer
            assert a.evidence_type == "screenshot"
            a.compute_sha256("image-bytes")
            assert a.sha256

        def test_evidence_envelope_tracks_refs() -> None:
            from autoqa_evidence_schema.models import EvidenceEnvelope
            env = EvidenceEnvelope(envelope_id="e1", evidence_refs=["a1", "a2"], provenance=["browser"])
            assert len(env.evidence_refs) == 2
    """)


def _test_model_routing() -> str:
    return dedent("""\
        from autoqa_cognitive_runtime.router import CognitiveRouter


        def test_dom_extraction_is_deterministic() -> None:
            decision = CognitiveRouter().classify("dom_extraction")
            assert decision.selected_model.value == "deterministic"

        def test_persona_drafting_is_fast() -> None:
            decision = CognitiveRouter().classify("persona_drafting")
            assert decision.selected_model.value == "fast"

        def test_visual_ambiguity_is_multimodal() -> None:
            decision = CognitiveRouter().classify("visual_ambiguity")
            assert decision.selected_model.value == "multimodal"

        def test_fault_localization_is_reasoning() -> None:
            decision = CognitiveRouter().classify("fault_localization")
            assert decision.selected_model.value == "reasoning"

        def test_patch_creation_is_coding() -> None:
            decision = CognitiveRouter().classify("patch_creation")
            assert decision.selected_model.value == "coding"

        def test_patch_verification_is_critic() -> None:
            decision = CognitiveRouter().classify("patch_verification")
            assert decision.selected_model.value == "critic"
    """)


def _test_external_reference_lock() -> str:
    return dedent("""\
        import json
        from pathlib import Path


        def test_lock_contains_all_repositories() -> None:
            lock_path = Path(__file__).resolve().parents[2] / "external" / "REFERENCE_LOCK.json"
            lock = json.loads(lock_path.read_text(encoding="utf-8"))
            names = {e["name"] for e in lock}
            assert names >= {"browser-use", "openhands", "uxagent", "stagehand"}

        def test_lock_entries_have_required_fields() -> None:
            lock_path = Path(__file__).resolve().parents[2] / "external" / "REFERENCE_LOCK.json"
            lock = json.loads(lock_path.read_text(encoding="utf-8"))
            for entry in lock:
                assert entry["commit"]
                assert entry["license"]
                assert entry["cloned_at"]
                assert entry["status"] == "CLONED"
    """)


def _test_qoder_permissions() -> str:
    return dedent("""\
        from pathlib import Path


        def _agent_tools(name: str) -> list[str]:
            text = (Path(__file__).resolve().parents[2] / ".qoder" / "agents" / f"{name}.md").read_text(encoding="utf-8")
            in_fm = False
            tools_value = ""
            for line in text.splitlines():
                if line.strip() == "---":
                    in_fm = not in_fm
                    continue
                if in_fm and line.startswith("tools:"):
                    tools_value = line.split(":", 1)[1].strip()
                    break
            return [t.strip() for t in tools_value.split(",") if t.strip()]


        def test_repository_analyst_is_read_only() -> None:
            tools = _agent_tools("repository-analyst")
            assert not any(t in tools for t in ("Bash", "Edit", "Write"))

        def test_fault_localizer_is_read_only() -> None:
            tools = _agent_tools("fault-localizer")
            assert not any(t in tools for t in ("Bash", "Edit", "Write"))

        def test_patch_agent_has_mutation_tools() -> None:
            tools = _agent_tools("patch-agent")
            assert {"Bash", "Edit", "Write"} <= set(tools)

        def test_verification_agent_no_edit_write() -> None:
            tools = _agent_tools("verification-agent")
            assert "Edit" not in tools
            assert "Write" not in tools
    """)


def _test_graph_freshness() -> str:
    return dedent("""\
        import json
        from pathlib import Path


        def test_graph_status_recorded() -> None:
            status_path = Path(__file__).resolve().parents[2] / "graphify-out" / "STATUS.json"
            assert status_path.exists()
            data = json.loads(status_path.read_text(encoding="utf-8"))
            assert "state" in data

        def test_graph_freshness_tracks_commit() -> None:
            status_path = Path(__file__).resolve().parents[2] / "graphify-out" / "STATUS.json"
            data = json.loads(status_path.read_text(encoding="utf-8"))
            assert "commit_sha" in data or "graph_commit" in data
    """)


def _test_secret_scanning() -> str:
    return dedent("""\
        import re
        from pathlib import Path


        def test_no_secrets_in_product_code() -> None:
            patterns = [
                re.compile(r'sk-[0-9A-Za-z]{20,}'),
                re.compile(r'gh[pousr]_[0-9A-Za-z]{20,}'),
                re.compile(r'AIza[0-9A-Za-z_-]{30,}'),
            ]
            root = Path(__file__).resolve().parents[2]
            for p in (root / "packages").rglob("*.py"):
                text = p.read_text(encoding="utf-8", errors="ignore")
                for pattern in patterns:
                    match = pattern.search(text)
                    assert not match, f"possible secret in {p}: {match.group(0)[:18]}"
    """)


def _write_package(
    name: str,
    import_name: str,
    deps: list[str],
    exports: list[str],
    modules: dict[str, str],
) -> None:
    write(f"packages/{name}/pyproject.toml", pyproject(name, import_name, deps))
    write(f"packages/{name}/src/{import_name}/__init__.py", package_init(import_name, exports))
    for module, content in modules.items():
        write(f"packages/{name}/src/{import_name}/{module}.py", content)


def _write_tests() -> None:
    write("tests/contracts/test_reproduce_guard.py", _test_reproduce_guard())
    write("tests/contracts/test_patch_acceptance_gate.py", _test_patch_acceptance_gate())
    write("tests/contracts/test_agent_protocol.py", _test_agent_protocol())
    write("tests/contracts/test_state_machine.py", _test_state_machine())
    write("tests/contracts/test_evidence_lineage.py", _test_evidence_lineage())
    write("tests/architecture/test_model_routing.py", _test_model_routing())
    write("tests/architecture/test_external_reference_lock.py", _test_external_reference_lock())
    write("tests/architecture/test_qoder_permissions.py", _test_qoder_permissions())
    write("tests/architecture/test_graph_freshness.py", _test_graph_freshness())
    write("tests/architecture/test_secret_scanning.py", _test_secret_scanning())


def main() -> None:
    _write_package(
        "shared",
        "autoqa_shared",
        [],
        ["core"],
        {"core": shared_models()},
    )
    _write_package(
        "contracts",
        "autoqa_contracts",
        ["autoqa-shared"],
        ["models", "gates"],
        {"models": contracts_models(), "gates": contracts_gates()},
    )
    _write_package(
        "agent-protocol",
        "autoqa_agent_protocol",
        ["autoqa-shared"],
        ["models", "state_machine"],
        {"models": agent_protocol_models(), "state_machine": agent_protocol_state_machine()},
    )
    _write_package(
        "evidence-schema",
        "autoqa_evidence_schema",
        ["autoqa-shared", "autoqa-contracts"],
        ["models"],
        {"models": evidence_schema_models()},
    )
    _write_package(
        "product-model",
        "autoqa_product_model",
        ["autoqa-shared"],
        ["persona", "journey", "intent", "invariant", "usability"],
        {
            "persona": product_model_persona(),
            "journey": product_model_journey(),
            "intent": product_model_intent(),
            "invariant": product_model_invariant(),
            "usability": product_model_usability(),
        },
    )
    _write_package(
        "product-intent-graph",
        "autoqa_product_intent_graph",
        ["autoqa-shared", "autoqa-product-model"],
        ["models"],
        {"models": product_intent_graph_models()},
    )
    _write_package(
        "cognitive-runtime",
        "autoqa_cognitive_runtime",
        ["autoqa-shared"],
        ["models", "policy", "router", "budget", "escalation"],
        {
            "models": cognitive_runtime_models(),
            "policy": cognitive_runtime_policy(),
            "router": cognitive_runtime_router(),
            "budget": cognitive_runtime_budget(),
            "escalation": cognitive_runtime_escalation(),
        },
    )
    _write_tests()
    print("part1: packages and tests generated")


if __name__ == "__main__":
    main()
