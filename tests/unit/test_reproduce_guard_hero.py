"""Tests for ReproduceGuard with hero demo scenarios.

Proves:
- A patch request is rejected after only one observation (no reproduction).
- A patch request is rejected without a deterministic assertion.
- A patch request is allowed after verified reproduction.
"""

from autoqa_contracts.gates import ReproduceGuard
from autoqa_contracts.models import PatchProposal, ReproductionResult, SourceLocation


def _patch() -> PatchProposal:
    return PatchProposal(
        description="fix discount",
        scope_summary="src/lib/pricing.ts",
        source_locations=[SourceLocation(file_path="src/lib/pricing.ts", symbol="calculateDiscount")],
    )


def test_patch_rejected_after_one_observation_no_reproduction() -> None:
    """A patch request is rejected when no reproduction result exists."""
    guard = ReproduceGuard()
    result = guard.validate(_patch(), None)
    assert not result.allowed
    assert "no reproduction result provided" in result.reasons


def test_patch_rejected_without_deterministic_assertion() -> None:
    """A patch request is rejected without a deterministic assertion."""
    guard = ReproduceGuard()
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        source_candidate_ids=["c1"],
        bounded_scope="src/lib/pricing.ts",
        expected_behavior="discount = subtotal * 0.10",
        sha256="abc123",
    )
    result = guard.validate(_patch(), repro)
    assert not result.allowed
    assert any("deterministic" in r for r in result.reasons)


def test_patch_allowed_after_verified_reproduction() -> None:
    """A patch request is allowed after verified reproduction."""
    guard = ReproduceGuard()
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        deterministic_assertion="assert discount_vnd == 20000: got 10000",
        expected_behavior="discount = subtotal * 0.10 = 20,000 VND",
        bounded_scope="src/lib/pricing.ts",
        source_candidate_ids=["c1"],
        sha256="abc123",
    )
    result = guard.validate(_patch(), repro)
    assert result.allowed
