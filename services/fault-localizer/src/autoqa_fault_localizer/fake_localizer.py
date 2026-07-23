from __future__ import annotations

from autoqa_contracts.models import (
    BugHypothesis,
    LocalizationSignal,
    ReproductionResult,
    RootCauseCandidate,
    SourceLocation,
)


class FakeFaultLocalizer:
    async def localize(
        self,
        reproduction: ReproductionResult,
        hypothesis: BugHypothesis,
    ) -> list[RootCauseCandidate]:
        return [
            RootCauseCandidate(
                file_path="src/main.py",
                symbol="login",
                line_start=10,
                line_end=12,
                score=0.95,
                supporting_evidence_ids=hypothesis.evidence_refs,
                signals=[
                    LocalizationSignal(
                        signal_type="dom_element",
                        source_location=SourceLocation(file_path="src/main.py"),
                        score=0.9,
                    )
                ],
                explanation="deterministic fake localizer returned the most likely location",
            )
        ]
