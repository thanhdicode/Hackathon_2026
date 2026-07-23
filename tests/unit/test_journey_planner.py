"""Tests for journey planner."""

from __future__ import annotations

from autoqa_product_intent_graph.builder import ProductIntentGraphBuilder
from autoqa_product_intent_graph.models import NodeType
from autoqa_product_model.journey_planner import JourneyPlanner
from autoqa_product_model.persona_engine import default_demo_personas


def test_planner_discovers_actions_from_pig():
    """The planner should discover actions from the PIG, not from hardcoded selectors."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(
        base_url="http://localhost:3000",
        dom_snapshots=[
            {
                "url": "http://localhost:3000",
                "elements": [
                    {"tag": "button", "text": "Add to Cart", "testid": "add-p1"},
                    {"tag": "a", "text": "Checkout", "href": "/checkout"},
                    {"tag": "input", "type": "text", "name": "coupon", "placeholder": "Coupon"},
                ],
            }
        ],
    )

    personas = default_demo_personas()
    persona = personas.personas[0]

    planner = JourneyPlanner()
    plan = planner.plan(pig, persona, persona.primary_goal)

    assert len(plan.candidate_actions) > 0
    action_types = [a.action_type for a in plan.candidate_actions]
    assert "click" in action_types
    assert "navigate" in action_types
    assert "type" in action_types


def test_planner_does_not_hardcode_pricing_ts():
    """The planner should not reference pricing.ts or calculateDiscount."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(base_url="http://localhost:3000", dom_snapshots=[])

    personas = default_demo_personas()
    persona = personas.personas[0]

    planner = JourneyPlanner()
    plan = planner.plan(pig, persona, persona.primary_goal)

    plan_json = plan.model_dump_json()
    assert "pricing.ts" not in plan_json
    assert "calculateDiscount" not in plan_json


def test_plan_has_success_and_abandonment_conditions():
    """The plan should include success and abandonment conditions."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(base_url="http://localhost:3000")

    personas = default_demo_personas()
    persona = personas.personas[0]

    planner = JourneyPlanner()
    plan = planner.plan(pig, persona, persona.primary_goal)

    assert plan.success_condition != ""
    assert plan.abandonment_condition != ""
    assert plan.max_steps > 0
    assert plan.max_time_seconds > 0
