from __future__ import annotations

from typing import Protocol, runtime_checkable

from autoqa_contracts.models import Journey, VerificationResult


@runtime_checkable
class ReplayPort(Protocol):
    async def replay_journey(self, journey: Journey) -> VerificationResult: ...
