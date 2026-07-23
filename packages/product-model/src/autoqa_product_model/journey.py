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
