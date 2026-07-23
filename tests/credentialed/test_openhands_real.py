"""Credentialed test: real OpenHands execution.

Only runs when OPENHANDS_API_KEY is set and OpenHands is installed.
Otherwise reports NOT_EXECUTED_MISSING_CREDENTIAL.
"""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pytest

from autoqa_contracts.models import BugHypothesis, ReproductionResult
from autoqa_patch.openhands_adapter import OpenHandsAdapter
from autoqa_patch.patch_models import DiagnosisRequest, PatchRequest
from autoqa_patch.workspace_manager import WorkspaceManager


def _has_openhands() -> bool:
    try:
        import importlib.metadata
        importlib.metadata.version("openhands")
        return True
    except Exception:
        return False


def _has_openhands_key() -> bool:
    return bool(os.environ.get("OPENHANDS_API_KEY"))


def _make_reproduction() -> ReproductionResult:
    return ReproductionResult(
        run_id="cred-test",
        producer="test",
        reproduced=True,
        deterministic_assertion="discount == round(subtotal * 0.10)",
        expected_behavior="discount = subtotal * 0.10",
        bounded_scope="pricing.ts",
    )


def _make_hypothesis() -> BugHypothesis:
    return BugHypothesis(
        summary="Coupon discount is fixed amount instead of percentage",
        symptom_description="discount = 10000 instead of 20000",
        evidence_refs=["art-1"],
        confidence=0.9,
    )


@pytest.mark.asyncio
async def test_openhands_real_diagnosis():
    """Execute a real OpenHands diagnosis session."""
    if not _has_openhands():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Install OpenHands in a Python 3.12 venv to run this test."
        )
    if not _has_openhands_key():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Set OPENHANDS_API_KEY to run this test."
        )

    with tempfile.TemporaryDirectory() as tmpdir:
        adapter = OpenHandsAdapter(
            repository_path=str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app"),
            api_key=os.environ["OPENHANDS_API_KEY"],
        )

        request = DiagnosisRequest(
            reproduction=_make_reproduction(),
            hypothesis=_make_hypothesis(),
            repository_path=str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app"),
        )

        result = await adapter.diagnose(request)
        assert result.diagnosis_id
        # Must not be blocked by installation (since we checked)
        assert "BLOCKED_BY_INSTALLATION" not in result.root_causes[0]

        # Verify execution metadata
        meta = adapter.execution_meta
        assert meta is not None
        assert meta.engine != "none"
        assert meta.real_model_invoked


@pytest.mark.asyncio
async def test_openhands_real_patch():
    """Execute a real OpenHands patch creation session."""
    if not _has_openhands():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Install OpenHands in a Python 3.12 venv to run this test."
        )
    if not _has_openhands_key():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Set OPENHANDS_API_KEY to run this test."
        )

    repo_path = str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app")
    adapter = OpenHandsAdapter(
        repository_path=repo_path,
        api_key=os.environ["OPENHANDS_API_KEY"],
    )

    from autoqa_patch.patch_models import DiagnosisResult
    request = PatchRequest(
        request_id="cred-patch-test",
        reproduction=_make_reproduction(),
        diagnosis=DiagnosisResult(
            diagnosis_id="cred-diag",
            root_causes=["Fixed amount in calculateDiscount"],
            recommended_patch_scope="pricing.ts",
        ),
        scope="pricing.ts",
    )

    result = await adapter.create_patch(request)
    # Must not be blocked by installation
    assert "BLOCKED_BY_INSTALLATION" not in (result.error or "")

    meta = adapter.execution_meta
    assert meta is not None
    assert meta.engine != "none"
