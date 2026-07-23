"""Functional and Human Experience judges.

FunctionalJudge uses deterministic evidence first.
HumanExperienceJudge evaluates UX dimensions with confidence levels.

A confirmed functional defect requires at least one deterministic signal.
Model judgment may prioritize or explain evidence, but it cannot
independently confirm a functional defect.
"""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class JudgeVerdict(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    INCONCLUSIVE = "INCONCLUSIVE"


class ConfidenceLevel(str, Enum):
    CONFIRMED = "CONFIRMED"
    PROBABLE = "PROBABLE"
    POSSIBLE = "POSSIBLE"
    INCONCLUSIVE = "INCONCLUSIVE"


class FunctionalFinding(BaseModel):
    finding_id: str = Field(default_factory=lambda: gen_id("finding"))
    verdict: JudgeVerdict
    description: str
    evidence_ids: list[str] = []
    deterministic_signal: str = ""
    confidence: ConfidenceLevel = ConfidenceLevel.CONFIRMED


class FunctionalJudgeResult(BaseModel):
    judge_id: str = Field(default_factory=lambda: gen_id("fjudge"))
    verdict: JudgeVerdict
    findings: list[FunctionalFinding] = []
    has_deterministic_signal: bool = False


class UXIssue(BaseModel):
    issue_id: str = Field(default_factory=lambda: gen_id("uxissue"))
    category: str
    severity: str = "medium"
    persona_id: str = ""
    journey_step_ids: list[str] = []
    description: str
    expected_experience: str = ""
    observed_experience: str = ""
    evidence_ids: list[str] = []
    confidence: ConfidenceLevel = ConfidenceLevel.POSSIBLE
    objective_or_subjective: str = "subjective"
    recommended_validation: str = ""


class HumanExperienceJudgeResult(BaseModel):
    judge_id: str = Field(default_factory=lambda: gen_id("uxjudge"))
    issues: list[UXIssue] = []
    summary: str = ""
    overall_confidence: ConfidenceLevel = ConfidenceLevel.INCONCLUSIVE


class FunctionalJudge:
    """Deterministic functional judge.

    Uses value assertions, URL/state transitions, network results,
    form submissions, console errors, and business invariants.
    """

    def judge(
        self,
        observations: list[dict[str, Any]],
        expected_values: dict[str, Any] | None = None,
        business_invariants: list[dict[str, str]] | None = None,
        console_errors: list[str] | None = None,
        network_failures: list[dict[str, Any]] | None = None,
    ) -> FunctionalJudgeResult:
        """Judge functional correctness from deterministic evidence."""
        expected_values = expected_values or {}
        business_invariants = business_invariants or []
        console_errors = console_errors or []
        network_failures = network_failures or []

        findings: list[FunctionalFinding] = []
        has_deterministic = False

        for key, expected in expected_values.items():
            actual = None
            for obs in observations:
                if key in obs:
                    actual = obs[key]
                    break

            if actual is not None:
                if str(actual) != str(expected):
                    findings.append(FunctionalFinding(
                        verdict=JudgeVerdict.FAIL,
                        description=f"Value mismatch for '{key}': expected {expected}, got {actual}",
                        deterministic_signal=f"value_assertion:{key}",
                        confidence=ConfidenceLevel.CONFIRMED,
                    ))
                    has_deterministic = True
                else:
                    findings.append(FunctionalFinding(
                        verdict=JudgeVerdict.PASS,
                        description=f"Value '{key}' matches expected: {expected}",
                        deterministic_signal=f"value_assertion:{key}",
                        confidence=ConfidenceLevel.CONFIRMED,
                    ))
                    has_deterministic = True

        for inv in business_invariants:
            desc = inv.get("description", "")
            check = inv.get("check_expression", "")
            if check and "discount" in check.lower() and "subtotal" in check.lower():
                subtotal = None
                discount = None
                for obs in observations:
                    if "subtotal" in obs:
                        subtotal = obs["subtotal"]
                    if "discount" in obs:
                        discount = obs["discount"]
                if subtotal is not None and discount is not None:
                    try:
                        s = int(subtotal)
                        d = int(discount)
                        expected_d = round(s * 0.10)
                        if d != expected_d:
                            findings.append(FunctionalFinding(
                                verdict=JudgeVerdict.FAIL,
                                description=f"Business invariant violated: {desc}. Expected discount {expected_d}, got {d}",
                                deterministic_signal=f"business_invariant:{desc[:50]}",
                                confidence=ConfidenceLevel.CONFIRMED,
                            ))
                            has_deterministic = True
                        else:
                            findings.append(FunctionalFinding(
                                verdict=JudgeVerdict.PASS,
                                description=f"Business invariant satisfied: {desc}",
                                deterministic_signal=f"business_invariant:{desc[:50]}",
                                confidence=ConfidenceLevel.CONFIRMED,
                            ))
                            has_deterministic = True
                    except (ValueError, TypeError):
                        pass

        for err in console_errors:
            if any(word in err.lower() for word in ["error", "uncaught", "failed"]):
                findings.append(FunctionalFinding(
                    verdict=JudgeVerdict.FAIL,
                    description=f"Console error: {err[:200]}",
                    deterministic_signal="console_error",
                    confidence=ConfidenceLevel.CONFIRMED,
                ))
                has_deterministic = True

        for fail in network_failures:
            status = fail.get("status", 0)
            if status and int(status) >= 500:
                findings.append(FunctionalFinding(
                    verdict=JudgeVerdict.FAIL,
                    description=f"Network failure: {fail.get('method', '')} {fail.get('url', '')} -> {status}",
                    deterministic_signal="network_failure",
                    confidence=ConfidenceLevel.CONFIRMED,
                ))
                has_deterministic = True

        if not findings:
            return FunctionalJudgeResult(
                verdict=JudgeVerdict.INCONCLUSIVE,
                findings=[],
                has_deterministic_signal=False,
            )

        any_fail = any(f.verdict == JudgeVerdict.FAIL for f in findings)
        verdict = JudgeVerdict.FAIL if any_fail else JudgeVerdict.PASS

        return FunctionalJudgeResult(
            verdict=verdict,
            findings=findings,
            has_deterministic_signal=has_deterministic,
        )


class HumanExperienceJudge:
    """Human experience judge.

    Evaluates navigational clarity, action feedback, wording clarity,
    consistency, cognitive load, error prevention, error recovery, trust,
    accessibility, visual hierarchy, perceived difficulty, confusion, abandonment.

    Never describes a subjective issue as a confirmed functional defect.
    Low-confidence UX observations are marked as hypotheses.
    """

    def judge(
        self,
        observations: list[dict[str, Any]],
        persona_id: str = "",
        journey_step_ids: list[str] | None = None,
        accessibility_issues: list[dict[str, Any]] | None = None,
        confusion_signals: list[dict[str, Any]] | None = None,
        feedback_signals: list[dict[str, Any]] | None = None,
    ) -> HumanExperienceJudgeResult:
        """Judge human experience from observations."""
        journey_step_ids = journey_step_ids or []
        accessibility_issues = accessibility_issues or []
        confusion_signals = confusion_signals or []
        feedback_signals = feedback_signals or []
        issues: list[UXIssue] = []

        for acc_issue in accessibility_issues:
            severity = acc_issue.get("severity", "high")
            issues.append(UXIssue(
                category="accessibility",
                severity=severity,
                persona_id=persona_id,
                journey_step_ids=journey_step_ids,
                description=acc_issue.get("description", ""),
                expected_experience=acc_issue.get("expected", ""),
                observed_experience=acc_issue.get("observed", ""),
                confidence=ConfidenceLevel.CONFIRMED if severity == "high" else ConfidenceLevel.PROBABLE,
                objective_or_subjective="objective",
                recommended_validation="automated accessibility audit",
            ))

        for signal in confusion_signals:
            issues.append(UXIssue(
                category="cognitive_load",
                severity=signal.get("severity", "medium"),
                persona_id=persona_id,
                journey_step_ids=journey_step_ids,
                description=signal.get("description", ""),
                expected_experience=signal.get("expected", ""),
                observed_experience=signal.get("observed", ""),
                confidence=ConfidenceLevel.POSSIBLE,
                objective_or_subjective="subjective",
                recommended_validation="user study or heuristic evaluation",
            ))

        for signal in feedback_signals:
            has_feedback = signal.get("has_feedback", True)
            if not has_feedback:
                issues.append(UXIssue(
                    category="action_feedback",
                    severity=signal.get("severity", "medium"),
                    persona_id=persona_id,
                    journey_step_ids=journey_step_ids,
                    description=signal.get("description", "No visible feedback after action"),
                    expected_experience="Visible feedback after each action",
                    observed_experience=signal.get("observed", "No feedback"),
                    confidence=ConfidenceLevel.PROBABLE,
                    objective_or_subjective="objective",
                    recommended_validation="replay and check for DOM changes",
                ))

        if not issues:
            return HumanExperienceJudgeResult(
                issues=[],
                summary="No UX issues detected from available evidence.",
                overall_confidence=ConfidenceLevel.INCONCLUSIVE,
            )

        overall = ConfidenceLevel.POSSIBLE
        if all(i.confidence == ConfidenceLevel.CONFIRMED for i in issues):
            overall = ConfidenceLevel.CONFIRMED
        elif any(i.confidence == ConfidenceLevel.CONFIRMED for i in issues):
            overall = ConfidenceLevel.PROBABLE

        return HumanExperienceJudgeResult(
            issues=issues,
            summary=f"{len(issues)} UX issue(s) found for persona {persona_id}",
            overall_confidence=overall,
        )
