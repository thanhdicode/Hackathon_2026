from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class BudgetTracker:
    cost_limit_usd: float = 10.0
    token_limit: int = 100_000
    time_limit_seconds: float = 600.0
    spent_usd: float = 0.0
    spent_tokens: int = 0
    spent_seconds: float = 0.0

    def record_invocation(self, cost_usd: float, tokens: int, seconds: float) -> None:
        self.spent_usd += cost_usd
        self.spent_tokens += tokens
        self.spent_seconds += seconds

    def is_exceeded(self) -> bool:
        return (
            self.spent_usd > self.cost_limit_usd
            or self.spent_tokens > self.token_limit
            or self.spent_seconds > self.time_limit_seconds
        )

    def remaining(self) -> dict[str, float]:
        return {
            "cost_usd": max(0.0, self.cost_limit_usd - self.spent_usd),
            "tokens": max(0, self.token_limit - self.spent_tokens),
            "seconds": max(0.0, self.time_limit_seconds - self.spent_seconds),
        }
