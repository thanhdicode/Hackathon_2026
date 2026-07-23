"""Routing policy for the cognitive runtime.

Example routing:
- DOM extraction       -> deterministic parser
- Persona drafting     -> fast model
- Visual ambiguity     -> multimodal model
- Fault localization   -> strong reasoning model
- Patch creation       -> coding model
- Patch verification   -> deterministic tests + independent verifier
"""

from __future__ import annotations

from autoqa_cognitive.models import (
    ModelTier,
    RoutingDecision,
    TaskClass,
    TaskComplexity,
)


class RoutingPolicy:
    """Deterministic routing policy. No LLM calls."""

    # Default routing table: task_class -> (model_tier, complexity)
    _ROUTING_TABLE: dict[TaskClass, tuple[ModelTier, TaskComplexity]] = {
        TaskClass.DOM_EXTRACTION: (ModelTier.DETERMINISTIC, TaskComplexity.DETERMINISTIC),
        TaskClass.PERSONA_DRAFTING: (ModelTier.FAST, TaskComplexity.LOW),
        TaskClass.VISUAL_AMBIGUITY: (ModelTier.MULTIMODAL, TaskComplexity.MEDIUM),
        TaskClass.FAULT_LOCALIZATION: (ModelTier.STRONG_REASONING, TaskComplexity.HIGH),
        TaskClass.PATCH_CREATION: (ModelTier.CODING, TaskComplexity.HIGH),
        TaskClass.PATCH_VERIFICATION: (ModelTier.DETERMINISTIC, TaskComplexity.DETERMINISTIC),
        TaskClass.JOURNEY_PLANNING: (ModelTier.FAST, TaskComplexity.MEDIUM),
        TaskClass.JUDGMENT: (ModelTier.STRONG_REASONING, TaskComplexity.MEDIUM),
        TaskClass.MEMORY_RETRIEVAL: (ModelTier.FAST, TaskComplexity.LOW),
    }

    # Escalation paths: tier -> escalate_to
    _ESCALATION_PATHS: dict[ModelTier, ModelTier] = {
        ModelTier.FAST: ModelTier.STRONG_REASONING,
        ModelTier.MULTIMODAL: ModelTier.STRONG_REASONING,
        ModelTier.STRONG_REASONING: ModelTier.STRONG_REASONING,  # top tier, no further escalation
        ModelTier.CODING: ModelTier.CODING,  # top tier for coding
    }

    def route(self, task_class: TaskClass) -> RoutingDecision:
        """Route a task to the appropriate model tier."""
        tier, complexity = self._ROUTING_TABLE.get(
            task_class, (ModelTier.FAST, TaskComplexity.MEDIUM)
        )

        escalate_to = self._ESCALATION_PATHS.get(tier)
        should_escalate = escalate_to is not None and escalate_to != tier

        return RoutingDecision(
            task_class=task_class,
            complexity=complexity,
            model_tier=tier,
            rationale=f"Task {task_class.value} routed to {tier.value} tier",
            estimated_cost_usd=self._estimate_cost(tier),
            estimated_tokens=self._estimate_tokens(tier),
            max_retries=3,
            escalate_on_failure=should_escalate,
            escalate_to=escalate_to if should_escalate else None,
        )

    def _estimate_cost(self, tier: ModelTier) -> float:
        costs = {
            ModelTier.DETERMINISTIC: 0.0,
            ModelTier.FAST: 0.001,
            ModelTier.MULTIMODAL: 0.01,
            ModelTier.STRONG_REASONING: 0.05,
            ModelTier.CODING: 0.03,
        }
        return costs.get(tier, 0.001)

    def _estimate_tokens(self, tier: ModelTier) -> int:
        tokens = {
            ModelTier.DETERMINISTIC: 0,
            ModelTier.FAST: 1000,
            ModelTier.MULTIMODAL: 2000,
            ModelTier.STRONG_REASONING: 4000,
            ModelTier.CODING: 3000,
        }
        return tokens.get(tier, 1000)
