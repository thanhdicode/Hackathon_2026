"""Unit tests for candidate ranking from the fault localizer."""

import asyncio
from pathlib import Path

import pytest

from autoqa_contracts.models import BugHypothesis, ReproductionResult
from autoqa_fault_localizer.fake_localizer import FaultLocalizer


def _hypothesis() -> BugHypothesis:
    return BugHypothesis(
        summary="SAVE10 coupon applies fixed 10,000 VND instead of 10%",
        symptom_description="Expected discount 20,000 VND, got 10,000 VND",
        evidence_refs=["ev1"],
        confidence=0.95,
    )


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


@pytest.fixture
def demo_app_path() -> str:
    return str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app")


def test_correct_file_ranks_first(demo_app_path: str) -> None:
    localizer = FaultLocalizer(repository_path=demo_app_path)
    candidates = asyncio.run(
        localizer.localize(_reproduction(), _hypothesis(), repository_path=demo_app_path)
    )
    assert len(candidates) > 0
    top = candidates[0]
    assert "pricing" in top.file_path.lower(), f"Expected pricing file, got {top.file_path}"
    assert top.symbol == "calculateDiscount"
    assert top.score > 0.5


def test_candidates_are_sorted_by_score(demo_app_path: str) -> None:
    localizer = FaultLocalizer(repository_path=demo_app_path)
    candidates = asyncio.run(
        localizer.localize(_reproduction(), _hypothesis(), repository_path=demo_app_path)
    )
    scores = [c.score for c in candidates]
    assert scores == sorted(scores, reverse=True)


def test_top_candidate_has_signals(demo_app_path: str) -> None:
    localizer = FaultLocalizer(repository_path=demo_app_path)
    candidates = asyncio.run(
        localizer.localize(_reproduction(), _hypothesis(), repository_path=demo_app_path)
    )
    assert len(candidates) > 0
    assert len(candidates[0].signals) > 0
