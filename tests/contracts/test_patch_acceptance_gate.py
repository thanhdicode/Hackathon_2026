from autoqa_contracts.gates import PatchAcceptanceGate, PatchAcceptanceContext
from autoqa_contracts.models import BuildResult, PatchProposal, ReproductionResult, SourceLocation, VerificationResult


def _verified_result() -> VerificationResult:
    return VerificationResult(
        run_id="r",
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


def _build() -> BuildResult:
    return BuildResult(run_id="r", producer="builder", passed=True)


def _context(human_approval: bool = True) -> PatchAcceptanceContext:
    return PatchAcceptanceContext(
        original_reproduction=ReproductionResult(run_id="r", producer="test", reproduced=True, sha256="abc"),
        patch=PatchProposal(
            description="fix",
            scope_summary="scope",
            source_locations=[SourceLocation(file_path="x.py")],
        ),
        build=_build(),
        verification=_verified_result(),
        human_approval=human_approval,
    )


def test_missing_human_approval_rejected() -> None:
    result = PatchAcceptanceGate().validate(_context(human_approval=False))
    assert not result.allowed
    assert any("human" in r for r in result.reasons)


def test_all_conditions_met_accepted() -> None:
    result = PatchAcceptanceGate().validate(_context())
    assert result.allowed
