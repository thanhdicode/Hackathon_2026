from __future__ import annotations

from autoqa_contracts.models import SourceLocation
from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult
from autoqa_patch.ports import CodeAgentPort


class FakeCodeAgent(CodeAgentPort):
    """Deterministic fake code agent for architecture tests."""

    async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
        return DiagnosisResult(
            diagnosis_id=request.request_id,
            root_causes=["fake root cause"],
            recommended_patch_scope=request.reproduction.bounded_scope,
        )

    async def create_patch(self, request: PatchRequest) -> PatchResult:
        from autoqa_contracts.models import PatchProposal
        return PatchResult(
            patch_id=request.request_id,
            proposal=PatchProposal(
                description="fake patch",
                scope_summary=request.scope,
                source_locations=[SourceLocation(file_path="src/main.py")],
            ),
            applied=True,
        )
