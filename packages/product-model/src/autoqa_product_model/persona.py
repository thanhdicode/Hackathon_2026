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
    background: str = ""
    experience_level: str = "intermediate"
    primary_goal: str = ""
    secondary_goals: list[str] = []
    behavior_patterns: list[str] = []
    trust_expectations: list[str] = []
    accessibility_needs: list[str] = []
    abandonment_conditions: list[str] = []
    success_criteria: list[str] = []
    viewport_width: int = 1280
    viewport_height: int = 720


class PersonaSet(BaseModel):
    set_id: str = Field(default_factory=lambda: gen_id("persona-set"))
    personas: list[Persona]
