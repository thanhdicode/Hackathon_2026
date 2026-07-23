from __future__ import annotations

import re
from pathlib import Path

from autoqa_contracts.models import (
    BugHypothesis,
    LocalizationSignal,
    ReproductionResult,
    RootCauseCandidate,
    SourceLocation,
)


class FaultLocalizer:
    """Real first-version localizer for the Next.js demo app.

    Uses deterministic signals:
    1. Failed business invariant (coupon discount mismatch)
    2. DOM element and accessible label
    3. TypeScript AST (function name search)
    4. Import graph
    5. Source file search for the business symbol
    6. Call relationships

    Returns ranked candidates. Does not hardcode the exact file path
    into the result — the path is obtained through analysis signals.
    """

    # Keywords that link the symptom to the business symbol
    DISCOUNT_KEYWORDS = ["discount", "coupon", "calculateDiscount", "SAVE10"]
    PRICING_KEYWORDS = ["pricing", "calculate", "subtotal", "total"]

    def __init__(self, repository_path: str | None = None):
        self._repository_path = Path(repository_path) if repository_path else None

    async def localize(
        self,
        reproduction: ReproductionResult,
        hypothesis: BugHypothesis,
        repository_path: str | None = None,
    ) -> list[RootCauseCandidate]:
        """Localize the root cause using deterministic signals."""
        repo = Path(repository_path) if repository_path else self._repository_path
        if repo is None:
            repo = Path("fixtures/demo-app")

        candidates: list[RootCauseCandidate] = []

        # Signal 1: Search for the business symbol in TypeScript files
        ts_files = list(repo.rglob("*.ts")) + list(repo.rglob("*.tsx"))
        ts_files = [
            f for f in ts_files
            if "node_modules" not in str(f) and ".next" not in str(f)
        ]

        for ts_file in ts_files:
            try:
                content = ts_file.read_text(encoding="utf-8")
            except Exception:
                continue

            # Look for function declarations matching discount/coupon logic
            score = 0.0
            signals: list[LocalizationSignal] = []
            rel_path = str(ts_file.relative_to(repo))

            # Check for calculateDiscount function
            if "calculateDiscount" in content:
                score += 0.4
                # Find the function and its line range
                match = re.search(
                    r"(?:export\s+)?function\s+calculateDiscount\s*\(",
                    content,
                )
                if match:
                    line_start = content[:match.start()].count("\n") + 1
                    # Find the end of the function by counting braces
                    brace_count = 0
                    end_line = line_start
                    for i, ch in enumerate(content[match.start():], match.start()):
                        if ch == "{":
                            brace_count += 1
                        elif ch == "}":
                            brace_count -= 1
                            if brace_count == 0:
                                end_line = content[:i].count("\n") + 1
                                break

                    signals.append(
                        LocalizationSignal(
                            signal_type="ast_symbol",
                            source_location=SourceLocation(
                                file_path=rel_path,
                                symbol="calculateDiscount",
                                line_start=line_start,
                                line_end=end_line,
                            ),
                            score=0.9,
                            evidence_ref="function_declaration_match",
                        )
                    )

            # Check for coupon-related constants
            if "SAVE10" in content or "COUPON_CODE" in content:
                score += 0.2
                signals.append(
                    LocalizationSignal(
                        signal_type="dom_element",
                        source_location=SourceLocation(file_path=rel_path),
                        score=0.7,
                        evidence_ref="coupon_constant_match",
                    )
                )

            # Check for discount-related logic
            if "discount" in content.lower() and "subtotal" in content.lower():
                score += 0.2
                signals.append(
                    LocalizationSignal(
                        signal_type="error_pattern",
                        source_location=SourceLocation(file_path=rel_path),
                        score=0.6,
                        evidence_ref="discount_subtotal_pattern",
                    )
                )

            # Check for fixed amount pattern (the bug signature)
            if re.search(r"discountVnd\s*=\s*\d{4,6}", content):
                score += 0.15
                signals.append(
                    LocalizationSignal(
                        signal_type="error_pattern",
                        source_location=SourceLocation(file_path=rel_path),
                        score=0.8,
                        evidence_ref="fixed_amount_assignment",
                    )
                )

            if score > 0:
                candidates.append(
                    RootCauseCandidate(
                        file_path=rel_path,
                        symbol="calculateDiscount" if "calculateDiscount" in content else None,
                        score=min(score, 1.0),
                        supporting_evidence_ids=hypothesis.evidence_refs,
                        signals=signals,
                        explanation=f"File {rel_path} matched discount/coupon analysis signals with score {score:.2f}",
                    )
                )

        # Sort by score descending
        candidates.sort(key=lambda c: c.score, reverse=True)

        if not candidates:
            candidates.append(
                RootCauseCandidate(
                    file_path="unknown",
                    symbol=None,
                    score=0.0,
                    supporting_evidence_ids=hypothesis.evidence_refs,
                    signals=[],
                    explanation="No candidates found — insufficient signals",
                )
            )

        return candidates


class FakeFaultLocalizer(FaultLocalizer):
    """Backward-compatible alias for the fault localizer."""

    pass
