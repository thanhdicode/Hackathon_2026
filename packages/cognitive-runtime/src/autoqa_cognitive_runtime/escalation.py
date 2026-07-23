from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class EscalationPolicy:
    max_retries: int = 3
    retry_backoff_seconds: float = 2.0
    escalation_model: str = "strong-reasoning"
    trigger_human_after_escalations: int = 2
    failures: list[str] = field(default_factory=list)

    def record_failure(self, reason: str) -> None:
        self.failures.append(reason)

    def should_escalate_model(self) -> bool:
        return len(self.failures) < self.max_retries and len(self.failures) > 0

    def should_request_human(self) -> bool:
        return len(self.failures) >= self.trigger_human_after_escalations
