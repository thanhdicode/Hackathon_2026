from __future__ import annotations

from autoqa_cognitive_runtime.models import ModelCapability, RoutingDecision, TaskComplexity
from autoqa_cognitive_runtime.policy import RoutingPolicy


class CognitiveRouter:
    def __init__(self, policy: RoutingPolicy | None = None) -> None:
        self.policy = policy or RoutingPolicy()

    def classify(self, task_type: str) -> RoutingDecision:
        complexity, capability = self.policy.task_defaults(task_type)
        decision = RoutingDecision(
            task_type=task_type,
            complexity=complexity,
            selected_model=capability,
            reasoning=f"{task_type} mapped to {complexity.value} complexity and {capability.value} model",
        )
        return decision

    def select_model(self, task_type: str, requested_complexity: TaskComplexity | None = None) -> ModelCapability:
        if requested_complexity:
            return self.policy.model_for_complexity(requested_complexity)
        return self.classify(task_type).selected_model
