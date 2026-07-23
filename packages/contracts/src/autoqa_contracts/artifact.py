"""Base artifact contract shared by all evidence and result types."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field


class EvidenceType(str, Enum):
    """Classification of evidence provenance."""

    RAW = "raw"
    DERIVED = "derived"
    MODEL_INFERENCE = "model_inference"
    HUMAN_ASSERTION = "human_assertion"
    DETERMINISTIC_VERIFICATION = "deterministic_verification"


class RedactionStatus(str, Enum):
    """Redaction state of an artifact."""

    NOT_REDACTED = "not_redacted"
    REDACTED = "redacted"
    SYNTHETIC = "synthetic"


class BaseArtifact(BaseModel):
    """Every artifact in the system carries these lineage fields.

    This ensures evidence is always traceable, hashable, and redaction-aware.
    """

    artifact_id: str = Field(default_factory=lambda: str(uuid4()))
    run_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    producer: str = Field(description="Agent or service that produced this artifact")
    evidence_type: EvidenceType
    storage_uri: str = Field(default="", description="Where the artifact payload is stored")
    sha256: str = Field(default="", description="Content hash for tamper detection")
    redaction_status: RedactionStatus = RedactionStatus.NOT_REDACTED

    model_config = {"use_enum_values": True}
