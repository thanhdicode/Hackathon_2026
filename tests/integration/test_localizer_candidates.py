"""Integration test: localizer → ranked candidates."""

import asyncio
from pathlib import Path

from autoqa_contracts.models import BugHypothesis, ReproductionResult
from autoqa_fault_localizer.fake_localizer import FaultLocalizer


def test_localizer_returns_ranked_candidates() -> None:
    demo_path = str(Path(__file__).resolve().parent.parent.parent / "fixtures" / "demo-app")
    localizer = FaultLocalizer(repository_path=demo_path)
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        deterministic_assertion="assert discount == 20000",
        expected_behavior="discount = subtotal * 0.10",
        bounded_scope="src/lib/pricing.ts",
        source_candidate_ids=["c1"],
        sha256="abc",
    )
    hyp = BugHypothesis(
        summary="test",
        symptom_description="wrong discount",
        evidence_refs=["e1"],
        confidence=0.9,
    )
    candidates = asyncio.run(localizer.localize(repro, hyp, repository_path=demo_path))
    assert len(candidates) > 0
    # Top candidate should be the pricing file
    assert "pricing" in candidates[0].file_path.lower()
    # All candidates have valid scores
    for c in candidates:
        assert 0.0 <= c.score <= 1.0
