"""Typed agent protocol shared by all agents.

No agent may return only free-form text. Each response must contain
structured_result, evidence, confidence, limitations, and recommended_next_action.
"""

from __future__ import annotations

from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class AgentStatus(str, Enum):
    """Required status values for every agent."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    WAITING_FOR_EVIDENCE = "WAITING_FOR_EVIDENCE"
    WAITING_FOR_HUMAN = "WAITING_FOR_HUMAN"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


class Budget(BaseModel):
    """Resource budget for a run or agent step."""

    max_tokens: int = 100_000
    max_cost_usd: float = 10.0
    max_seconds: int = 600
    max_attempts: int = 3

    tokens_used: int = 0
    cost_usd: float = 0.0
    seconds_elapsed: int = 0
    attempts_used: int = 0

    @property
    def exhausted(self) -> bool:
        return (
            self.tokens_used >= self.max_tokens
            or self.cost_usd >= self.max_cost_usd
            or self.seconds_elapsed >= self.max_seconds
            or self.attempts_used >= self.max_attempts
        )


class AgentMetrics(BaseModel):
    """Metrics tracked during agent execution."""

    duration_ms: int = 0
    tokens_consumed: int = 0
    cost_usd: float = 0.0
    evidence_collected: int = 0
    retries: int = 0


class AgentState(BaseModel):
    """Required state for every agent in the system."""

    run_id: str = Field(default_factory=lambda: str(uuid4()))
    workspace_id: str = ""
    current_phase: str = "INGEST"
    attempt: int = 0
    budget: Budget = Field(default_factory=Budget)
    inputs: dict[str, Any] = Field(default_factory=dict)
    evidence_ids: list[str] = Field(default_factory=list)
    decision: str = ""
    confidence: float = Field(ge=0.0, le=1.0, default=0.0)
    next_action: str = ""
    errors: list[str] = Field(default_factory=list)
    metrics: AgentMetrics = Field(default_factory=AgentMetrics)
    status: AgentStatus = AgentStatus.PENDING

    model_config = {"use_enum_values": True}


class AgentResponse(BaseModel):
    """Required response structure for every agent.

    No agent may return only free-form text.
    """

    agent_step_id: str = Field(default_factory=lambda: str(uuid4()))
    agent_name: str
    run_id: str
    status: AgentStatus = AgentStatus.SUCCEEDED
    summary: str = ""
    structured_result: dict[str, Any] = Field(default_factory=dict)
    evidence: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0, default=0.0)
    limitations: list[str] = Field(default_factory=list)
    recommended_next_action: str = ""
    cost_usd: float = 0.0
    duration_ms: int = 0
    retryable: bool = False
    stop_reason: str | None = None

    model_config = {"use_enum_values": True}
