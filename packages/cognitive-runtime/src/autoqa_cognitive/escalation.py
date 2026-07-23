"""Escalation policy for the cognitive runtime."""

from __future__ import annotations

from autoqa_cognitive.models import ModelTier, RoutingDecision


class EscalationPolicy:
    """Determines when and how to escalate model failures.

    - Independent critic: a separate model reviews the primary output.
    - Independent verifier: deterministic tests plus a separate verifier model.
    - Failure learning: repeated failures at a tier trigger escalation.
    """

    MAX_FAILURES_PER_TIER = 2

    def __init__(self):
        self._failure_counts: dict[str, int] = {}

    def record_failure(self, task_class: str) -> int:
        """Record a failure for a task class. Returns the new failure count."""
        self._failure_counts[task_class] = self._failure_counts.get(task_class, 0) + 1
        return self._failure_counts[task_class]

    def reset(self, task_class: str) -> None:
        """Reset failure count for a task class after success."""
        self._failure_counts.pop(task_class, None)

    def should_escalate(self, decision: RoutingDecision) -> bool:
        """Check if failures warrant escalation."""
        if not decision.escalate_on_failure:
            return False
        count = self._failure_counts.get(decision.task_class.value, 0)
        return count >= self.MAX_FAILURES_PER_TIER

    def requires_independent_critic(self, decision: RoutingDecision) -> bool:
        """Determine if an independent critic is needed."""
        return decision.model_tier in (
            ModelTier.STRONG_REASONING.value,
            ModelTier.CODING.value,
        )

    def requires_independent_verifier(self, decision: RoutingDecision) -> bool:
        """Determine if independent verification is needed."""
        return decision.task_class.value in (
            "patch_creation",
            "patch_verification",
        )
