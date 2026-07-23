from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from autoqa_contracts.models import Artifact


class ScreenshotEvidence(Artifact):
    evidence_type: str = "screenshot"


class DOMEvidence(Artifact):
    evidence_type: str = "dom_snapshot"
    selector: str | None = None
    element_count: int = Field(default=0, ge=0)


class AccessibilityEvidence(Artifact):
    evidence_type: str = "accessibility_tree"
    node_count: int = Field(default=0, ge=0)


class ConsoleEvidence(Artifact):
    evidence_type: str = "console_event"
    level: Literal["log", "warn", "error", "info"] = "log"
    message: str = ""


class NetworkEvidence(Artifact):
    evidence_type: str = "network_event"
    method: str | None = None
    url: str | None = None
    status_code: int | None = None


class EvidenceEnvelope(BaseModel):
    envelope_id: str
    evidence_refs: list[str]
    provenance: list[str]
