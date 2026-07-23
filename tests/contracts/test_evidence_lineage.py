from autoqa_contracts.models import ScreenshotArtifact
from autoqa_evidence_schema.models import DOMEvidence


def test_artifact_has_required_fields() -> None:
    a = ScreenshotArtifact(run_id="r1", producer="browser")
    assert a.artifact_id
    assert a.run_id
    assert a.created_at
    assert a.producer
    assert a.evidence_type == "screenshot"
    a.compute_sha256("image-bytes")
    assert a.sha256

def test_evidence_envelope_tracks_refs() -> None:
    from autoqa_evidence_schema.models import EvidenceEnvelope
    env = EvidenceEnvelope(envelope_id="e1", evidence_refs=["a1", "a2"], provenance=["browser"])
    assert len(env.evidence_refs) == 2
