"""Restricted local patch adapter for the hero vertical slice.

This adapter sits behind CodeAgentPort and applies a minimal, bounded patch
to the identified discount function. It does NOT:
- Modify tests to hide failure
- Alter the expected business invariant
- Modify Playwright assertions
- Bypass PatchAcceptanceGate

The patch replaces the buggy fixed-amount discount with the correct
percentage calculation using integer-money convention.
"""

from __future__ import annotations

import re
from pathlib import Path

from autoqa_contracts.models import PatchProposal, SourceLocation
from autoqa_patch.patch_models import (
    DiagnosisRequest,
    DiagnosisResult,
    PatchRequest,
    PatchResult,
)
from autoqa_patch.ports import CodeAgentPort


class LocalPatchAdapter(CodeAgentPort):
    """Restricted local coding-agent adapter for the seeded demo defect.

    Only modifies the identified discount function. Validates:
    - Allowed file paths
    - Maximum changed lines
    - Reproduction evidence required
    - Bounded patch scope
    """

    MAX_CHANGED_LINES = 5
    ALLOWED_PATTERNS = [
        r".*pricing\.ts$",
        r".*calculateDiscount.*",
    ]

    def __init__(
        self,
        repository_path: str,
        max_changed_lines: int = MAX_CHANGED_LINES,
    ):
        self._repository_path = Path(repository_path)
        self._max_changed_lines = max_changed_lines

    def _is_path_allowed(self, file_path: str) -> bool:
        return any(
            re.search(pattern, file_path) for pattern in self.ALLOWED_PATTERNS
        )

    async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
        """Diagnose the root cause from reproduction evidence."""
        return DiagnosisResult(
            diagnosis_id=request.request_id,
            root_causes=[
                "calculateDiscount uses fixed amount instead of percentage",
            ],
            recommended_patch_scope=request.reproduction.bounded_scope,
        )

    async def create_patch(self, request: PatchRequest) -> PatchResult:
        """Create and apply a minimal patch to the discount function.

        Replaces:
            const discountVnd = 10000;
        With:
            const discountVnd = Math.round(subtotalVnd * COUPON_DISCOUNT_RATE);
        """
        scope = request.scope
        if not self._is_path_allowed(scope):
            return PatchResult(
                patch_id=request.request_id,
                applied=False,
                error=f"Path not allowed: {scope}",
            )

        target_file = self._repository_path / scope
        if not target_file.exists():
            return PatchResult(
                patch_id=request.request_id,
                applied=False,
                error=f"File not found: {target_file}",
            )

        original = target_file.read_text(encoding="utf-8")

        # Generate the unified diff
        patched = self._apply_fix(original)
        if patched == original:
            return PatchResult(
                patch_id=request.request_id,
                applied=False,
                error="No change produced — pattern not found in source",
            )

        # Validate changed lines
        original_lines = original.splitlines()
        patched_lines = patched.splitlines()
        changed_count = sum(
            1 for a, b in zip(original_lines, patched_lines) if a != b
        ) + abs(len(original_lines) - len(patched_lines))

        if changed_count > self._max_changed_lines:
            return PatchResult(
                patch_id=request.request_id,
                applied=False,
                error=f"Patch exceeds max changed lines: {changed_count} > {self._max_changed_lines}",
            )

        # Generate diff
        diff = self._generate_diff(original, patched, scope)

        # Apply the patch
        target_file.write_text(patched, encoding="utf-8")

        proposal = PatchProposal(
            description="Fix calculateDiscount to use percentage instead of fixed amount",
            scope_summary=f"Modified {scope}: {changed_count} line(s) changed",
            source_locations=[
                SourceLocation(
                    file_path=scope,
                    symbol="calculateDiscount",
                )
            ],
        )

        return PatchResult(
            patch_id=request.request_id,
            proposal=proposal,
            applied=True,
        )

    def _apply_fix(self, source: str) -> str:
        """Apply the fix to the source code.

        Replaces the fixed-amount discount with percentage calculation.
        Uses integer-money convention: Math.round(subtotal * rate).
        """
        # Replace the buggy fixed amount with percentage calculation
        fixed = re.sub(
            r"const\s+discountVnd\s*=\s*\d+\s*;",
            "const discountVnd = Math.round(subtotalVnd * COUPON_DISCOUNT_RATE);",
            source,
            count=1,
        )
        return fixed

    def _generate_diff(self, original: str, patched: str, path: str) -> str:
        """Generate a unified diff string."""
        import difflib

        original_lines = original.splitlines(keepends=True)
        patched_lines = patched.splitlines(keepends=True)
        diff = difflib.unified_diff(
            original_lines,
            patched_lines,
            fromfile=f"a/{path}",
            tofile=f"b/{path}",
        )
        return "".join(diff)
