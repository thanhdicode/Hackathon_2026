from __future__ import annotations

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class Invariant(BaseModel):
    invariant_id: str = Field(default_factory=lambda: gen_id("invariant"))
    description: str
    severity: str = "high"
    check_expression: str | None = None
