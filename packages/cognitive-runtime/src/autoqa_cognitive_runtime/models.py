from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class TaskComplexity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ModelCapability(str, Enum):
    FAST = "fast"
    REASONING = "reasoning"
    CODING = "coding"
    MULTIMODAL = "multimodal"
    DETERMINISTIC = "deterministic"
    CRITIC = "critic"


class Confidence(BaseModel):
    score: float = Field(ge=0.0, le=1.0)
    explanation: str | None = None
    supporting_evidence_refs: list[str] = []


class RoutingDecision(BaseModel):
    decision_id: str = Field(default_factory=lambda: gen_id("route"))
    task_type: str
    complexity: TaskComplexity
    selected_model: ModelCapability
    reasoning: str
    token_budget: int = 0
    cost_budget_usd: float = 0.0
    time_budget_seconds: float = 0.0
    fallback_model: ModelCapability | None = None


class CostEstimate(BaseModel):
    estimate_id: str = Field(default_factory=lambda: gen_id("cost-est"))
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    estimated_usd: float = 0.0
