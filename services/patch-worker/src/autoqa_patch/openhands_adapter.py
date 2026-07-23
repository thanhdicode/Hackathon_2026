from __future__ import annotations

from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult
from autoqa_patch.ports import CodeAgentPort


class OpenHandsAdapter(CodeAgentPort):
    """Scaffold adapter for OpenHands SDK or service integration.

    This adapter does not import OpenHands internals at the top level.
    Runtime integration is behind this port and configured via environment.
    """

    async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
        return DiagnosisResult(
            diagnosis_id=request.request_id,
            root_causes=["scaffold: no OpenHands runtime available"],
            recommended_patch_scope=request.reproduction.bounded_scope,
        )

    async def create_patch(self, request: PatchRequest) -> PatchResult:
        return PatchResult(
            patch_id=request.request_id,
            applied=False,
            error="OpenHands runtime not available in architecture scaffold",
        )
