"""Integration test: verifier → acceptance gate."""

from autoqa_contracts.gates import PatchAcceptanceContext, PatchAcceptanceGate
from autoqa_contracts.models import (
    BuildResult,
    PatchProposal,
    ReproductionResult,
    SourceLocation,
    VerificationResult,
)


def test_verifier_can_reject_patch() -> None:
    """The verifier must be able to reject a patch."""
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
    patch = PatchProposal(
        description="fix",
        scope_summary="src/lib/pricing.ts",
        source_locations=[SourceLocation(file_path="src/lib/pricing.ts", symbol="calculateDiscount")],
    )
    build = BuildResult(run_id="r1", producer="builder", passed=True)

    # Failing verification
    failing_verification = VerificationResult(
        run_id="r1",
        producer="verifier",
        build_passed=True,
        unit_tests_passed=False,
        integration_tests_passed=False,
        browser_replay_passed=False,
        regression_passed=False,
        deterministic_assertions_passed=False,
        no_new_severe_console_errors=True,
        independent_verifier_accepted=False,
        before_after_evidence_available=True,
        human_approval_available=True,
        verdict="fail",
    )

    ctx = PatchAcceptanceContext(
        original_reproduction=repro,
        patch=patch,
        build=build,
        verification=failing_verification,
        human_approval=True,
    )
    gate = PatchAcceptanceGate()
    result = gate.validate(ctx)
    assert not result.allowed


def test_verifier_accepts_passing_patch() -> None:
    """The acceptance gate passes when all conditions are met."""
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
    patch = PatchProposal(
        description="fix",
        scope_summary="src/lib/pricing.ts",
        source_locations=[SourceLocation(file_path="src/lib/pricing.ts", symbol="calculateDiscount")],
    )
    build = BuildResult(run_id="r1", producer="builder", passed=True)

    passing_verification = VerificationResult(
        run_id="r1",
        producer="verifier",
        build_passed=True,
        unit_tests_passed=True,
        integration_tests_passed=True,
        browser_replay_passed=True,
        regression_passed=True,
        deterministic_assertions_passed=True,
        no_new_severe_console_errors=True,
        independent_verifier_accepted=True,
        before_after_evidence_available=True,
        human_approval_available=True,
        verdict="pass",
    )

    ctx = PatchAcceptanceContext(
        original_reproduction=repro,
        patch=patch,
        build=build,
        verification=passing_verification,
        human_approval=True,
    )
    gate = PatchAcceptanceGate()
    result = gate.validate(ctx)
    assert result.allowed
