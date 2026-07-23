"""Tests for persona validation."""

from __future__ import annotations

from autoqa_product_model.persona import Persona
from autoqa_product_model.persona_engine import PersonaValidator, default_demo_personas


def test_valid_personas_pass():
    """All default demo personas should pass validation."""
    personas = default_demo_personas()
    valid, reasons = PersonaValidator.validate_set(personas)
    assert valid, f"Default personas should be valid: {reasons}"


def test_vague_persona_fails():
    """A persona with vague success criteria should fail."""
    persona = Persona(
        name="Vague user",
        role="shopper",
        goals=["buy stuff"],
        primary_goal="buy stuff",
        success_criteria=["ok"],
    )
    valid, reasons = PersonaValidator.validate(persona)
    assert not valid
    assert any("vague_success_criteria" in r for r in reasons)


def test_no_goal_fails():
    """A persona with no primary goal should fail."""
    persona = Persona(
        name="Goalless user",
        role="shopper",
        goals=[],
        primary_goal="",
        success_criteria=["complete purchase"],
    )
    valid, reasons = PersonaValidator.validate(persona)
    assert not valid
    assert any("no_concrete_goal" in r for r in reasons)


def test_impossible_constraint_fails():
    """A persona with impossible constraints should fail."""
    persona = Persona(
        name="Impossible user",
        role="shopper",
        goals=["buy stuff"],
        primary_goal="buy stuff",
        success_criteria=["complete purchase successfully"],
        constraints=["never fail"],
    )
    valid, reasons = PersonaValidator.validate(persona)
    assert not valid
    assert any("impossible_constraint" in r for r in reasons)


def test_duplicated_behavior_fails():
    """A persona with duplicated behavior patterns should fail."""
    persona = Persona(
        name="Duplicate user",
        role="shopper",
        goals=["buy stuff"],
        primary_goal="buy stuff",
        success_criteria=["complete purchase successfully"],
        behavior_patterns=["clicks buttons", "clicks buttons"],
    )
    valid, reasons = PersonaValidator.validate(persona)
    assert not valid
    assert any("duplicated_behavior" in r for r in reasons)


def test_unsupported_assumption_fails():
    """A persona with unsupported assumptions should fail."""
    persona = Persona(
        name="Telepathic user",
        role="shopper",
        goals=["buy stuff"],
        primary_goal="buy stuff",
        success_criteria=["complete purchase successfully"],
        assumptions=["uses telepathy to navigate"],
    )
    valid, reasons = PersonaValidator.validate(persona)
    assert not valid
    assert any("unsupported_assumption" in r for r in reasons)
