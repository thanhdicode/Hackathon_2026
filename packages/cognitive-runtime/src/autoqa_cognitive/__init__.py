"""Adaptive Cognitive Runtime.

Internal AI amplifier with:
- Cheap-model-first
- Task complexity classification
- Model capability matching
- Token, cost, and time budgets
- Retry and escalation policies
- Independent critic and verifier
- Structured confidence
- Tool selection and memory retrieval
- Failure learning

No external model API calls in this phase.
"""

from autoqa_cognitive.models import (
    TaskClass,
    TaskComplexity,
    ModelTier,
    ModelCapability,
    RoutingDecision,
)
from autoqa_cognitive.router import ModelRouter
from autoqa_cognitive.budget import BudgetTracker
from autoqa_cognitive.escalation import EscalationPolicy
from autoqa_cognitive.policy import RoutingPolicy

__all__ = [
    "TaskClass",
    "TaskComplexity",
    "ModelTier",
    "ModelCapability",
    "RoutingDecision",
    "ModelRouter",
    "BudgetTracker",
    "EscalationPolicy",
    "RoutingPolicy",
]
