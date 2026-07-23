from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from autoqa_contracts.models import Workspace


@runtime_checkable
class WorkspaceRepositoryPort(Protocol):
    async def save(self, workspace: Workspace) -> None: ...
    async def get(self, workspace_id: str) -> Workspace | None: ...


@runtime_checkable
class RunEventSinkPort(Protocol):
    async def emit(self, event: dict[str, Any]) -> None: ...
