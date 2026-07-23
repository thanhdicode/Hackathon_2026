"""Budget tracker for the cognitive runtime."""

from __future__ import annotations

from autoqa_agent_protocol.protocol import Budget


class BudgetTracker:
    """Tracks token, cost, and time budgets across a run."""

    def __init__(self, budget: Budget | None = None):
        self._budget = budget or Budget()

    @property
    def budget(self) -> Budget:
        return self._budget

    def record_usage(self, tokens: int = 0, cost_usd: float = 0.0, seconds: int = 0) -> None:
        """Record resource usage."""
        self._budget.tokens_used += tokens
        self._budget.cost_usd += cost_usd
        self._budget.seconds_elapsed += seconds

    def record_attempt(self) -> None:
        """Record a retry attempt."""
        self._budget.attempts_used += 1

    def can_proceed(self) -> bool:
        """Check if the budget allows further work."""
        return not self._budget.exhausted

    def remaining_tokens(self) -> int:
        return max(0, self._budget.max_tokens - self._budget.tokens_used)

    def remaining_cost(self) -> float:
        return max(0.0, self._budget.max_cost_usd - self._budget.cost_usd)

    def remaining_seconds(self) -> int:
        return max(0, self._budget.max_seconds - self._budget.seconds_elapsed)

    def remaining_attempts(self) -> int:
        return max(0, self._budget.max_attempts - self._budget.attempts_used)
