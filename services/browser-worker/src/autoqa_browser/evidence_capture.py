"""Evidence capture for the browser worker.

Normalizes and redacts browser artifacts (screenshots, DOM, AX, console, network).
"""

from __future__ import annotations

import re
from typing import Any

from autoqa_contracts.artifact import EvidenceType, RedactionStatus
from autoqa_contracts.models import (
    AccessibilityArtifact,
    ConsoleArtifact,
    DOMArtifact,
    NetworkArtifact,
    ScreenshotArtifact,
)


class EvidenceCapture:
    """Captures and normalizes browser evidence into typed artifacts."""

    # Patterns to redact from artifacts
    _REDACT_PATTERNS = [
        (re.compile(r"(?i)(password|passwd|pwd)\s*[=:]\s*\S+"), r"\1=REDACTED"),
        (re.compile(r"(?i)(token|api[_-]?key|secret)\s*[=:]\s*\S+"), r"\1=REDACTED"),
        (re.compile(r"(?i)(authorization\s*:\s*bearer)\s+\S+"), r"\1 REDACTED"),
        (re.compile(r"(?i)(cookie\s*:)\s*\S+"), r"\1 REDACTED"),
    ]

    def _redact(self, text: str) -> str:
        """Redact sensitive patterns from text."""
        for pattern, replacement in self._REDACT_PATTERNS:
            text = pattern.sub(replacement, text)
        return text

    def capture_screenshot(
        self, run_id: str, producer: str, data: bytes, url: str, format: str = "png"
    ) -> ScreenshotArtifact:
        return ScreenshotArtifact(
            run_id=run_id,
            producer=producer,
            evidence_type=EvidenceType.RAW,
            storage_uri=f"artifact://{run_id}/screenshot",
            sha256=data.hex()[:64] if data else "",
            redaction_status=RedactionStatus.NOT_REDACTED,
            format=format,
            page_url=url,
        )

    def capture_dom(
        self, run_id: str, producer: str, html: str, url: str
    ) -> DOMArtifact:
        redacted = self._redact(html)
        return DOMArtifact(
            run_id=run_id,
            producer=producer,
            evidence_type=EvidenceType.RAW,
            storage_uri=f"artifact://{run_id}/dom",
            html=redacted,
            redaction_status=(
                RedactionStatus.REDACTED if redacted != html else RedactionStatus.NOT_REDACTED
            ),
        )

    def capture_accessibility(
        self, run_id: str, producer: str, ax_tree: str, violations: list[dict[str, Any]] | None = None
    ) -> AccessibilityArtifact:
        return AccessibilityArtifact(
            run_id=run_id,
            producer=producer,
            evidence_type=EvidenceType.RAW,
            storage_uri=f"artifact://{run_id}/ax",
            ax_tree_json=ax_tree,
            violations=violations or [],
        )

    def capture_console(
        self, run_id: str, producer: str, messages: list[dict[str, Any]], stacks: list[str] | None = None
    ) -> ConsoleArtifact:
        redacted_messages = [
            {**m, "text": self._redact(str(m.get("text", "")))} for m in messages
        ]
        return ConsoleArtifact(
            run_id=run_id,
            producer=producer,
            evidence_type=EvidenceType.RAW,
            storage_uri=f"artifact://{run_id}/console",
            level="mixed",
            messages=redacted_messages,
            stack_traces=stacks or [],
        )

    def capture_network(
        self, run_id: str, producer: str, request_data: dict[str, Any]
    ) -> NetworkArtifact:
        redacted_headers = {
            k: self._redact(v) if k.lower() in ("authorization", "cookie", "set-cookie") else v
            for k, v in {**request_data.get("request_headers", {}), **request_data.get("response_headers", {})}.items()
        }
        return NetworkArtifact(
            run_id=run_id,
            producer=producer,
            evidence_type=EvidenceType.RAW,
            storage_uri=f"artifact://{run_id}/network",
            method=request_data.get("method", "GET"),
            url=request_data.get("url", ""),
            status_code=request_data.get("status_code", 0),
            request_headers=redacted_headers,
            response_headers=redacted_headers,
            duration_ms=request_data.get("duration_ms", 0),
        )
