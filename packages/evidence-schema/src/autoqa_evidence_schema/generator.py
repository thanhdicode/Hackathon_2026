"""JSON Schema generation and artifact validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from autoqa_contracts.artifact import BaseArtifact
from autoqa_contracts.models import (
    BrowserObservation,
    ScreenshotArtifact,
    DOMArtifact,
    AccessibilityArtifact,
    ConsoleArtifact,
    NetworkArtifact,
    BugHypothesis,
    ReproductionResult,
    RootCauseCandidate,
    PatchProposal,
    BuildResult,
    VerificationResult,
    RegressionResult,
    AgentDecision,
    ModelInvocation,
    CostEvent,
    MemoryRecord,
)

# All artifact types that should have generated JSON Schemas
ARTIFACT_TYPES: list[type[BaseModel]] = [
    BrowserObservation,
    ScreenshotArtifact,
    DOMArtifact,
    AccessibilityArtifact,
    ConsoleArtifact,
    NetworkArtifact,
    BugHypothesis,
    ReproductionResult,
    RootCauseCandidate,
    PatchProposal,
    BuildResult,
    VerificationResult,
    RegressionResult,
    AgentDecision,
    ModelInvocation,
    CostEvent,
    MemoryRecord,
]


def generate_json_schemas(output_dir: str | Path | None = None) -> dict[str, dict[str, Any]]:
    """Generate JSON Schemas for all artifact types.

    If output_dir is provided, writes each schema as a .schema.json file.
    """
    schemas: dict[str, dict[str, Any]] = {}
    for model_cls in ARTIFACT_TYPES:
        schema = model_cls.model_json_schema()
        schemas[model_cls.__name__] = schema
        if output_dir is not None:
            out = Path(output_dir) / f"{model_cls.__name__.lower()}.schema.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    return schemas


def validate_artifact(artifact: BaseArtifact) -> list[str]:
    """Validate an artifact and return a list of issues (empty = valid)."""
    issues: list[str] = []
    if not artifact.run_id:
        issues.append("run_id is required")
    if not artifact.producer:
        issues.append("producer is required")
    if not artifact.evidence_type:
        issues.append("evidence_type is required")
    return issues
