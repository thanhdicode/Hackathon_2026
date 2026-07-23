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
