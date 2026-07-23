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
