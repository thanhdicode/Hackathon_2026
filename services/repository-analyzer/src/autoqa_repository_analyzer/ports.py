from __future__ import annotations

from typing import Protocol, runtime_checkable

from autoqa_contracts.models import RepositoryTarget


@runtime_checkable
class RepositoryAnalyzerPort(Protocol):
    async def analyze(self, target: RepositoryTarget) -> dict[str, object]: ...
