"""Tests for FunctionalJudge and HumanExperienceJudge."""

from __future__ import annotations

from autoqa_browser.judges import (
    ConfidenceLevel,
    FunctionalJudge,
    HumanExperienceJudge,
    JudgeVerdict,
)


def test_functional_bug_requires_deterministic_evidence():
    """A functional FAIL requires a deterministic signal."""
    judge = FunctionalJudge()
    result = judge.judge(
        observations=[{"subtotal": 200000, "discount": 10000, "total": 190000}],
        business_invariants=[{
            "description": "discount = subtotal * 0.10",
            "check_expression": "discount == round(subtotal * 0.10)",
        }],
    )
    assert result.verdict == JudgeVerdict.FAIL
    assert result.has_deterministic_signal
    assert any(f.confidence == ConfidenceLevel.CONFIRMED for f in result.findings)


def test_subjective_ux_not_promoted_to_confirmed_defect():
    """A subjective UX finding should not become a confirmed functional defect."""
    judge = HumanExperienceJudge()
    result = judge.judge(
        observations=[],
        persona_id="p1",
        confusion_signals=[{
            "description": "Layout is confusing",
            "severity": "medium",
            "expected": "Clear layout",
            "observed": "Cluttered",
        }],
    )
    assert len(result.issues) == 1
    assert result.issues[0].objective_or_subjective == "subjective"
    assert result.issues[0].confidence != ConfidenceLevel.CONFIRMED


def test_low_confidence_remains_hypothesis():
    """Low-confidence findings should remain POSSIBLE, not CONFIRMED."""
    judge = HumanExperienceJudge()
    result = judge.judge(
        observations=[],
        persona_id="p1",
        confusion_signals=[{
            "description": "Maybe confusing",
            "severity": "low",
        }],
    )
    assert result.issues[0].confidence == ConfidenceLevel.POSSIBLE


def test_functional_pass_with_correct_values():
    """Correct values should produce a PASS verdict."""
    judge = FunctionalJudge()
    result = judge.judge(
        observations=[{"subtotal": 200000, "discount": 20000, "total": 180000}],
        business_invariants=[{
            "description": "discount = subtotal * 0.10",
            "check_expression": "discount == round(subtotal * 0.10)",
        }],
    )
    assert result.verdict == JudgeVerdict.PASS


def test_inconclusive_without_evidence():
    """No evidence should produce INCONCLUSIVE."""
    judge = FunctionalJudge()
    result = judge.judge(observations=[])
    assert result.verdict == JudgeVerdict.INCONCLUSIVE
    assert not result.has_deterministic_signal


def test_accessibility_issue_is_objective():
    """Accessibility issues should be marked objective."""
    judge = HumanExperienceJudge()
    result = judge.judge(
        observations=[],
        persona_id="p1",
        accessibility_issues=[{
            "description": "Button has no accessible name",
            "severity": "high",
            "expected": "ARIA label",
            "observed": "No label",
        }],
    )
    assert len(result.issues) == 1
    assert result.issues[0].objective_or_subjective == "objective"
    assert result.issues[0].confidence == ConfidenceLevel.CONFIRMED
