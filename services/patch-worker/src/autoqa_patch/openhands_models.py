"""Structured models for OpenHands integration.

These models define the input/output contract between AutoQA and OpenHands
behind CodeAgentPort. OpenHands never receives a predetermined patch or
exact replacement code.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class OpenHandsDiagnosisInput(BaseModel):
    """Input for OpenHands diagnosis phase."""

    request_id: str = Field(default_factory=lambda: gen_id("oh-diag"))
    repository_sandbox_path: str
    defect_report: str
    reproduction_summary: str
    business_invariant: str
    ranked_candidates: list[dict[str, Any]] = Field(default_factory=list)
    allowed_file_paths: list[str] = Field(default_factory=list)
    allowed_commands: list[str] = Field(default_factory=list)
    build_command: str | None = None
    test_command: str | None = None
    max_changed_files: int = 3
    max_changed_lines: int = 50


class OpenHandsDiagnosisOutput(BaseModel):
    """Output from OpenHands diagnosis phase."""

    diagnosis_id: str
    root_cause_explanation: str = ""
    files_inspected: list[str] = Field(default_factory=list)
    commands_executed: list[str] = Field(default_factory=list)
    uncertainty: str = ""
    limitations: list[str] = Field(default_factory=list)
    evidence_refs: list[str] = Field(default_factory=list)
    error: str | None = None


class OpenHandsPatchInput(BaseModel):
    """Input for OpenHands patch creation phase."""

    request_id: str = Field(default_factory=lambda: gen_id("oh-patch"))
    repository_sandbox_path: str
    diagnosis: OpenHandsDiagnosisOutput
    defect_report: str
    reproduction_summary: str
    business_invariant: str
    allowed_file_paths: list[str] = Field(default_factory=list)
    allowed_commands: list[str] = Field(default_factory=list)
    build_command: str | None = None
    test_command: str | None = None
    max_changed_files: int = 3
    max_changed_lines: int = 50


class OpenHandsPatchOutput(BaseModel):
    """Output from OpenHands patch creation phase."""

    patch_id: str
    proposed_diff: str = ""
    files_changed: list[str] = Field(default_factory=list)
    tests_added_or_updated: list[str] = Field(default_factory=list)
    uncertainty: str = ""
    limitations: list[str] = Field(default_factory=list)
    evidence_refs: list[str] = Field(default_factory=list)
    error: str | None = None
    applied: bool = False


class OpenHandsExecutionMeta(BaseModel):
    """Metadata about an OpenHands execution."""

    engine: str = "unknown"
    version: str | None = None
    real_model_invoked: bool = False
    fallback_used: bool = False
    platform: str = ""
    wsl_used: bool = False
    duration_seconds: float = 0.0
