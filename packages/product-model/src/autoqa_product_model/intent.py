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
