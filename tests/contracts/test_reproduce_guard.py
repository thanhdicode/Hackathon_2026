from autoqa_contracts.gates import ReproduceGuard
from autoqa_contracts.models import PatchProposal, ReproductionResult, SourceLocation


def _patch() -> PatchProposal:
    return PatchProposal(
        description="fix login",
        scope_summary="src/auth/login.py",
        source_locations=[SourceLocation(file_path="src/auth/login.py", symbol="login")],
    )

def test_missing_reproduction_is_rejected() -> None:
    guard = ReproduceGuard()
    result = guard.validate(_patch(), None)
    assert not result.allowed
    assert "no reproduction result provided" in result.reasons

def test_reproduction_without_assertion_is_rejected() -> None:
    guard = ReproduceGuard()
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        source_candidate_ids=["c1"],
        bounded_scope="src/auth/login.py",
        expected_behavior="user logs in",
        sha256="abc123",
    )
    result = guard.validate(_patch(), repro)
    assert not result.allowed
    assert any("deterministic" in r for r in result.reasons)

def test_fully_satisfied_reproduction_is_allowed() -> None:
    guard = ReproduceGuard()
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        deterministic_assertion="assert login succeeds",
        expected_behavior="user logs in",
        bounded_scope="src/auth/login.py",
        source_candidate_ids=["c1"],
        sha256="abc123",
    )
    result = guard.validate(_patch(), repro)
    assert result.allowed
