"""Unit tests for evidence hashing."""

from autoqa_contracts.models import ScreenshotArtifact, ReproductionResult


def test_artifact_sha256_is_deterministic() -> None:
    a = ScreenshotArtifact(run_id="r1", producer="browser")
    a.compute_sha256("image-bytes")
    b = ScreenshotArtifact(run_id="r2", producer="browser")
    b.compute_sha256("image-bytes")
    assert a.sha256 == b.sha256
    assert len(a.sha256) == 64


def test_artifact_different_content_different_hash() -> None:
    a = ScreenshotArtifact(run_id="r1", producer="browser")
    a.compute_sha256("content-a")
    b = ScreenshotArtifact(run_id="r1", producer="browser")
    b.compute_sha256("content-b")
    assert a.sha256 != b.sha256


def test_reproduction_evidence_frozen() -> None:
    repro = ReproductionResult(
        run_id="r1",
        producer="test",
        reproduced=True,
        deterministic_assertion="assert x",
        expected_behavior="x should be y",
        bounded_scope="src/main.py",
        source_candidate_ids=["c1"],
    )
    repro.compute_sha256("evidence-content")
    assert repro.sha256 is not None
    assert len(repro.sha256) == 64
