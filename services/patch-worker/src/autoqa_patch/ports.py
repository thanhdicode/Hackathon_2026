from __future__ import annotations

from typing import Protocol, runtime_checkable

from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult


@runtime_checkable
class CodeAgentPort(Protocol):
    async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult: ...
    async def create_patch(self, request: PatchRequest) -> PatchResult: ...
