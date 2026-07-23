"""Persona engine.

Provides persona definitions and deterministic validation.
Persona generation may use an LLM, but persona validation is deterministic.

Rejects personas with:
- no concrete goal
- impossible constraints
- unsupported product assumptions
- duplicated behavior
- vague success criteria
"""

from __future__ import annotations

from autoqa_product_model.persona import Persona, PersonaSet


class PersonaValidator:
    """Deterministic validation of persona definitions."""

    @staticmethod
    def validate(persona: Persona) -> tuple[bool, list[str]]:
        """Validate a persona. Returns (valid, reasons)."""
        reasons: list[str] = []

        if not persona.primary_goal.strip():
            reasons.append("no_concrete_goal: primary_goal is empty")

        if not persona.goals:
            reasons.append("no_concrete_goal: goals list is empty")

        if not persona.success_criteria:
            reasons.append("vague_success_criteria: no success criteria defined")

        for crit in persona.success_criteria:
            words = crit.strip().split()
            if len(words) < 3:
                reasons.append(f"vague_success_criteria: '{crit}' is too short")
                break

        impossible_markers = ["never fail", "always succeed", "infinite", "0ms", "0 seconds"]
        for constraint in persona.constraints:
            lower = constraint.lower()
            for marker in impossible_markers:
                if marker in lower:
                    reasons.append(f"impossible_constraint: '{constraint}'")
                    break

        if persona.assumptions:
            unsupported = ["telepathy", "mind reading", "infinite budget", "time travel"]
            for assumption in persona.assumptions:
                lower = assumption.lower()
                for marker in unsupported:
                    if marker in lower:
                        reasons.append(f"unsupported_assumption: '{assumption}'")
                        break

        if len(persona.behavior_patterns) > 0:
            seen: set[str] = set()
            for pattern in persona.behavior_patterns:
                key = pattern.strip().lower()
                if key in seen:
                    reasons.append(f"duplicated_behavior: '{pattern}'")
                    break
                seen.add(key)

        if persona.experience_level not in ("beginner", "intermediate", "expert"):
            reasons.append(f"invalid_experience_level: {persona.experience_level}")

        return len(reasons) == 0, reasons

    @staticmethod
    def validate_set(personas: PersonaSet) -> tuple[bool, list[str]]:
        """Validate a set of personas."""
        all_reasons: list[str] = []
        for p in personas.personas:
            valid, reasons = PersonaValidator.validate(p)
            if not valid:
                all_reasons.extend([f"[{p.name}] {r}" for r in reasons])
        return len(all_reasons) == 0, all_reasons


def default_demo_personas() -> PersonaSet:
    """Return the three demo personas for the checkout application."""
    return PersonaSet(personas=[
        Persona(
            name="First-time value-conscious customer",
            role="shopper",
            background="New visitor who has never used this site before. Cares about getting a good deal.",
            experience_level="beginner",
            primary_goal="Purchase products with the SAVE10 coupon and verify the discount is correct",
            secondary_goals=[
                "Understand the total cost before checkout",
                "Ensure the discount is applied transparently",
            ],
            goals=[
                "Purchase products with the SAVE10 coupon",
                "Verify the discount is correct",
            ],
            constraints=[
                "Budget is limited to 200,000 VND",
                "Must see clear breakdown of discount and total",
            ],
            behavior_patterns=[
                "Reads labels carefully before clicking",
                "Checks totals after applying coupon",
                "Compares discount amount to subtotal",
            ],
            trust_expectations=[
                "Discount should be a percentage of subtotal",
                "Total should equal subtotal minus discount",
            ],
            accessibility_needs=[],
            abandonment_conditions=[
                "Discount amount seems wrong",
                "Total does not match subtotal minus discount",
            ],
            success_criteria=[
                "Coupon SAVE10 is accepted",
                "Discount equals 10 percent of subtotal",
                "Total equals subtotal minus discount",
            ],
            viewport_width=1280,
            viewport_height=720,
        ),
        Persona(
            name="Impatient mobile-style customer",
            role="shopper",
            background="Busy user on a narrow screen who skims content and expects immediate feedback.",
            experience_level="intermediate",
            primary_goal="Quickly purchase products with a coupon on a narrow viewport",
            secondary_goals=[
                "Complete checkout with minimal steps",
                "See immediate feedback after each action",
            ],
            goals=[
                "Quickly purchase products with a coupon",
            ],
            constraints=[
                "Narrow viewport (375px)",
                "Low patience for unclear state",
            ],
            behavior_patterns=[
                "Skims labels without reading fully",
                "Expects visible feedback after each action",
                "Abandons flows with unclear state",
            ],
            trust_expectations=[
                "Actions should produce visible results immediately",
            ],
            accessibility_needs=[],
            abandonment_conditions=[
                "No feedback after clicking apply coupon",
                "Checkout page is confusing on narrow screen",
            ],
            success_criteria=[
                "Coupon is applied within 3 interactions",
                "Visible feedback after applying coupon",
                "Total is clearly visible on narrow screen",
            ],
            viewport_width=375,
            viewport_height=667,
        ),
        Persona(
            name="Accessibility-sensitive customer",
            role="shopper",
            background="Keyboard-only user who depends on accessible labels and focus order.",
            experience_level="intermediate",
            primary_goal="Complete purchase using keyboard navigation with accessible labels",
            secondary_goals=[
                "All interactive elements must be keyboard reachable",
                "Errors must be announced and actionable",
            ],
            goals=[
                "Complete purchase using keyboard only",
            ],
            constraints=[
                "No mouse usage",
                "Depends on ARIA labels and focus order",
            ],
            behavior_patterns=[
                "Uses Tab to navigate between elements",
                "Relies on screen reader for labels",
                "Expects errors to be announced",
            ],
            trust_expectations=[
                "All buttons have accessible names",
                "Form inputs have associated labels",
            ],
            accessibility_needs=[
                "Keyboard navigation for all interactive elements",
                "ARIA labels on all buttons and inputs",
                "Logical focus order",
                "Error messages announced via aria-live",
            ],
            abandonment_conditions=[
                "Interactive element not keyboard reachable",
                "Button has no accessible name",
                "Form input has no label",
            ],
            success_criteria=[
                "All buttons reachable via Tab",
                "Coupon input has accessible label",
                "Apply coupon button has accessible name",
                "Discount and total values are announced",
            ],
            viewport_width=1280,
            viewport_height=720,
        ),
    ])
