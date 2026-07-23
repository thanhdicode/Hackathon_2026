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
