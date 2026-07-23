from __future__ import annotations

from autoqa_cognitive_runtime.models import ModelCapability, TaskComplexity


class RoutingPolicy:
    def model_for_complexity(self, complexity: TaskComplexity) -> ModelCapability:
        mapping = {
            TaskComplexity.LOW: ModelCapability.FAST,
            TaskComplexity.MEDIUM: ModelCapability.REASONING,
            TaskComplexity.HIGH: ModelCapability.REASONING,
            TaskComplexity.CRITICAL: ModelCapability.CODING,
        }
        return mapping.get(complexity, ModelCapability.REASONING)

    def task_defaults(self, task_type: str) -> tuple[TaskComplexity, ModelCapability]:
        defaults = {
            "dom_extraction": (TaskComplexity.LOW, ModelCapability.DETERMINISTIC),
            "persona_drafting": (TaskComplexity.LOW, ModelCapability.FAST),
            "visual_ambiguity": (TaskComplexity.MEDIUM, ModelCapability.MULTIMODAL),
            "fault_localization": (TaskComplexity.HIGH, ModelCapability.REASONING),
            "patch_creation": (TaskComplexity.HIGH, ModelCapability.CODING),
            "patch_verification": (TaskComplexity.MEDIUM, ModelCapability.CRITIC),
            "memory_retrieval": (TaskComplexity.LOW, ModelCapability.FAST),
        }
        return defaults.get(task_type.lower(), (TaskComplexity.MEDIUM, ModelCapability.REASONING))
