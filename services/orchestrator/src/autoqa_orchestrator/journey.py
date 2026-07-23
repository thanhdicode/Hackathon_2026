"""Typed journey for the hero demo checkout flow.

Defines the deterministic steps the browser agent must execute.
"""

from __future__ import annotations

from autoqa_contracts.models import Journey, JourneyStep, Persona


HERO_PERSONA = Persona(
    name="Budget Shopper",
    role="customer",
    goals=["Complete checkout with coupon SAVE10"],
    constraints=["Subtotal must reach 200,000 VND"],
)


def build_hero_journey() -> Journey:
    """Build the typed hero journey for the checkout coupon test."""
    steps = [
        JourneyStep(description="Open the demo application home page"),
        JourneyStep(description="Add product p1 (Wireless Mouse, 80,000 VND) to cart"),
        JourneyStep(description="Add product p2 (USB Keyboard, 120,000 VND) to cart"),
        JourneyStep(description="Navigate to checkout page"),
        JourneyStep(description="Enter coupon code SAVE10"),
        JourneyStep(description="Apply the coupon"),
        JourneyStep(description="Read subtotal value"),
        JourneyStep(description="Read discount value"),
        JourneyStep(description="Read final total value"),
        JourneyStep(description="Compare result against business invariant"),
        JourneyStep(description="Record failure evidence if invariant is violated"),
    ]
    return Journey(
        name="Hero Checkout with SAVE10 Coupon",
        persona_id=HERO_PERSONA.persona_id,
        steps=steps,
        success_criteria=[
            "Subtotal equals 200,000 VND",
            "Discount equals 20,000 VND (10% of subtotal)",
            "Total equals 180,000 VND",
        ],
    )
