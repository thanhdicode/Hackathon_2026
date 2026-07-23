from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id, now_utc


class AgentStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    WAITING_FOR_EVIDENCE = "WAITING_FOR_EVIDENCE"
    WAITING_FOR_HUMAN = "WAITING_FOR_HUMAN"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


class AgentState(BaseModel):
    run_id: str
    workspace_id: str
    current_phase: str
    attempt: int = 0
    budget: dict[str, float] = {}
    inputs: dict[str, Any] = {}
    evidence_ids: list[str] = []
    decision: str | None = None
    confidence: float = Field(ge=0.0, le=1.0, default=0.0)
    next_action: str | None = None
    errors: list[str] = []
    metrics: dict[str, float] = {}
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)


class AgentResponse(BaseModel):
    summary: str
    structured_result: dict[str, Any]
    evidence: list[str]
    confidence: float = Field(ge=0.0, le=1.0)
    limitations: list[str] = []
    recommended_next_action: str | None = None
