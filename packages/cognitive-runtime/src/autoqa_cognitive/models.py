"""Cognitive runtime models."""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class TaskClass(str, Enum):
    """Classification of task types for model routing."""

    DOM_EXTRACTION = "dom_extraction"
    PERSONA_DRAFTING = "persona_drafting"
    VISUAL_AMBIGUITY = "visual_ambiguity"
    FAULT_LOCALIZATION = "fault_localization"
    PATCH_CREATION = "patch_creation"
    PATCH_VERIFICATION = "patch_verification"
    JOURNEY_PLANNING = "journey_planning"
    JUDGMENT = "judgment"
    MEMORY_RETRIEVAL = "memory_retrieval"


class TaskComplexity(str, Enum):
    """Complexity levels for task classification."""

    DETERMINISTIC = "deterministic"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ModelTier(str, Enum):
    """Model capability tiers, cheapest first."""

    DETERMINISTIC = "deterministic"
    FAST = "fast"
    MULTIMODAL = "multimodal"
    STRONG_REASONING = "strong_reasoning"
    CODING = "coding"


class ModelCapability(BaseModel):
    """Capabilities and cost of a model tier."""

    tier: ModelTier
    provider: str = ""
    model_name: str = ""
    cost_per_1k_tokens: float = 0.0
    max_tokens: int = 4096
    supports_vision: bool = False
    supports_tools: bool = False

    model_config = {"use_enum_values": True}


class RoutingDecision(BaseModel):
    """A routing decision made by the cognitive runtime."""

    task_class: TaskClass
    complexity: TaskComplexity
    model_tier: ModelTier
    rationale: str = ""
    estimated_cost_usd: float = 0.0
    estimated_tokens: int = 0
    max_retries: int = 3
    escalate_on_failure: bool = False
    escalate_to: ModelTier | None = None

    model_config = {"use_enum_values": True}
