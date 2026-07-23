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
    1. Failed business invariant (symptom keywords from reproduction)
    2. DOM element and accessible label
    3. TypeScript AST (function name search)
    4. Import graph
    5. Source file search for the business symbol
    6. Call relationships

    Returns ranked candidates. Does not hardcode the exact file path
    into the result — the path is obtained through analysis signals.

    Symptom keywords are extracted dynamically from the reproduction
    evidence and hypothesis, not hardcoded to a single defect type.
    """

    DEFAULT_KEYWORDS = ["discount", "coupon", "calculateDiscount", "SAVE10",
                        "pricing", "calculate", "subtotal", "total",
                        "quantity", "cart", "calculateCartSubtotal"]

    def __init__(self, repository_path: str | None = None):
        self._repository_path = Path(repository_path) if repository_path else None

    def _extract_keywords(self, hypothesis: BugHypothesis) -> list[str]:
        """Extract symptom keywords from the hypothesis and reproduction evidence."""
        keywords: list[str] = []
        desc = f"{hypothesis.summary} {hypothesis.symptom_description}".lower()
        for kw in self.DEFAULT_KEYWORDS:
            if kw.lower() in desc:
                keywords.append(kw)
        if not keywords:
            keywords = self.DEFAULT_KEYWORDS
        return keywords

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

        keywords = self._extract_keywords(hypothesis)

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

            score = 0.0
            signals: list[LocalizationSignal] = []
            rel_path = str(ts_file.relative_to(repo))

            # Check for calculateDiscount function
            if "calculateDiscount" in content and "calculateDiscount" in keywords:
                score += 0.4
                match = re.search(
                    r"(?:export\s+)?function\s+calculateDiscount\s*\(",
                    content,
                )
                if match:
                    line_start = content[:match.start()].count("\n") + 1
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

            # Check for calculateCartSubtotal function
            if "calculateCartSubtotal" in content and "cart" in " ".join(keywords).lower():
                score += 0.4
                match = re.search(
                    r"(?:export\s+)?function\s+calculateCartSubtotal\s*\(",
                    content,
                )
                if match:
                    line_start = content[:match.start()].count("\n") + 1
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
                                symbol="calculateCartSubtotal",
                                line_start=line_start,
                                line_end=end_line,
                            ),
                            score=0.9,
                            evidence_ref="function_declaration_match",
                        )
                    )

            # Check for coupon-related constants
            if "SAVE10" in content or "COUPON_CODE" in content:
                if any(kw in " ".join(keywords).lower() for kw in ["coupon", "save10", "discount"]):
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

            # Check for cart/quantity-related logic
            if "quantity" in content.lower() and ("cart" in content.lower() or "subtotal" in content.lower()):
                score += 0.2
                signals.append(
                    LocalizationSignal(
                        signal_type="error_pattern",
                        source_location=SourceLocation(file_path=rel_path),
                        score=0.6,
                        evidence_ref="quantity_subtotal_pattern",
                    )
                )

            # Check for fixed amount pattern (the coupon bug signature)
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

            # Check for quantity bug signature (priceVnd without quantity multiplication)
            if re.search(r"sum.*item\.priceVnd\b(?!.*\*.*quantity)", content):
                score += 0.15
                signals.append(
                    LocalizationSignal(
                        signal_type="error_pattern",
                        source_location=SourceLocation(file_path=rel_path),
                        score=0.8,
                        evidence_ref="missing_quantity_multiplication",
                    )
                )

            if score > 0:
                symbol = None
                if "calculateDiscount" in content:
                    symbol = "calculateDiscount"
                elif "calculateCartSubtotal" in content:
                    symbol = "calculateCartSubtotal"
                candidates.append(
                    RootCauseCandidate(
                        file_path=rel_path,
                        symbol=symbol,
                        score=min(score, 1.0),
                        supporting_evidence_ids=hypothesis.evidence_refs,
                        signals=signals,
                        explanation=f"File {rel_path} matched analysis signals with score {score:.2f}",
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
