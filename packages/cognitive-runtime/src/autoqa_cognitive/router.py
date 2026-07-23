"""Model router for the cognitive runtime."""

from __future__ import annotations

from autoqa_cognitive.models import RoutingDecision, TaskClass
from autoqa_cognitive.policy import RoutingPolicy


class ModelRouter:
    """Routes tasks to model tiers using a deterministic policy.

    Cheap-model-first: always starts with the lowest-cost tier that can
    handle the task, and escalates only on failure.
    """

    def __init__(self, policy: RoutingPolicy | None = None):
        self._policy = policy or RoutingPolicy()

    def route(self, task_class: TaskClass) -> RoutingDecision:
        """Route a task class to a model tier."""
        return self._policy.route(task_class)

    def should_escalate(self, decision: RoutingDecision, failed: bool) -> bool:
        """Check if a failed task should be escalated to a higher tier."""
        return failed and decision.escalate_on_failure and decision.escalate_to is not None
