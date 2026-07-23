"""Unit tests for patch scope validation."""

import asyncio
from pathlib import Path

import pytest

from autoqa_contracts.models import (
    BugHypothesis,
    ReproductionResult,
)
from autoqa_patch.local_patch_adapter import LocalPatchAdapter
from autoqa_patch.patch_models import DiagnosisResult, PatchRequest


def _reproduction() -> ReproductionResult:
    return ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        deterministic_assertion="assert discount == 20000",
        expected_behavior="discount = subtotal * 0.10",
        bounded_scope="src/lib/pricing.ts",
        source_candidate_ids=["c1"],
        sha256="abc123",
    )


def _hypothesis() -> BugHypothesis:
    return BugHypothesis(
        summary="test",
        symptom_description="test",
        evidence_refs=["ev1"],
        confidence=0.9,
    )


@pytest.fixture
def demo_app_path() -> str:
    return str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app")


@pytest.fixture
def restore_buggy(demo_app_path: str):
    import subprocess
    import sys

    repo_root = Path(__file__).resolve().parent.parent.parent
    subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "restore_fixture.py"), "buggy"],
        check=True,
        capture_output=True,
    )
    yield
    subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "restore_fixture.py"), "buggy"],
        check=True,
        capture_output=True,
    )


def test_patch_allowed_path(demo_app_path: str, restore_buggy) -> None:
    adapter = LocalPatchAdapter(repository_path=demo_app_path)
    diagnosis = DiagnosisResult(
        diagnosis_id="d1",
        root_causes=["fixed amount"],
        recommended_patch_scope="src/lib/pricing.ts",
    )
    request = PatchRequest(
        request_id="p1",
        reproduction=_reproduction(),
        diagnosis=diagnosis,
        scope="src/lib/pricing.ts",
    )
    result = asyncio.run(adapter.create_patch(request))
    assert result.applied


def test_patch_rejected_for_disallowed_path(demo_app_path: str) -> None:
    adapter = LocalPatchAdapter(repository_path=demo_app_path)
    diagnosis = DiagnosisResult(
        diagnosis_id="d1",
        root_causes=["test"],
        recommended_patch_scope="src/app/page.tsx",
    )
    request = PatchRequest(
        request_id="p1",
        reproduction=_reproduction(),
        diagnosis=diagnosis,
        scope="src/app/page.tsx",
    )
    result = asyncio.run(adapter.create_patch(request))
    assert not result.applied
    assert "not allowed" in (result.error or "").lower()


def test_patch_minimal_change(demo_app_path: str, restore_buggy) -> None:
    adapter = LocalPatchAdapter(repository_path=demo_app_path, max_changed_lines=5)
    diagnosis = DiagnosisResult(
        diagnosis_id="d1",
        root_causes=["fixed amount"],
        recommended_patch_scope="src/lib/pricing.ts",
    )
    request = PatchRequest(
        request_id="p1",
        reproduction=_reproduction(),
        diagnosis=diagnosis,
        scope="src/lib/pricing.ts",
    )
    result = asyncio.run(adapter.create_patch(request))
    assert result.applied
    assert result.proposal is not None
    assert "calculateDiscount" in (result.proposal.source_locations[0].symbol or "")
