from __future__ import annotations

from typing import Protocol, runtime_checkable

from autoqa_contracts.models import BugHypothesis, ReproductionResult, RootCauseCandidate


@runtime_checkable
class FaultLocalizerPort(Protocol):
    async def localize(
        self,
        reproduction: ReproductionResult,
        hypothesis: BugHypothesis,
    ) -> list[RootCauseCandidate]: ...
