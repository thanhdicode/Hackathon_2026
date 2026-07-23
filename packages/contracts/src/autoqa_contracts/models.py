from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id, now_utc, sha256_text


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
