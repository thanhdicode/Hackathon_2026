"""Autonomous journey planner.

Converts a ProductIntentGraph + Persona + Goal into a JourneyPlan.

The planner does NOT receive hardcoded knowledge of pricing.ts or calculateDiscount().
It discovers controls through the ProductIntentGraph, which was built from browser
observations of the rendered website.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from autoqa_product_intent_graph.models import Node, NodeType, ProductIntentGraph, Relationship
from autoqa_product_model.persona import Persona
from autoqa_shared.core import gen_id


class PlannedAction(BaseModel):
    action_id: str = Field(default_factory=lambda: gen_id("action"))
    description: str
    semantic_target: str = ""
    action_type: str = ""
    expected_outcome: str = ""
    fallback_description: str = ""


class JourneyPlan(BaseModel):
    plan_id: str = Field(default_factory=lambda: gen_id("plan"))
    persona_id: str
    goal: str
    assumptions: list[str] = []
    starting_state: str = "start at base URL"
    candidate_actions: list[PlannedAction] = []
    recovery_actions: list[PlannedAction] = []
    success_condition: str = ""
    abandonment_condition: str = ""
    max_steps: int = 20
    max_time_seconds: int = 120
    max_model_cost_usd: float = 0.50


class JourneyPlanner:
    """Plans a journey from a ProductIntentGraph and Persona.

    Discovers available actions from the PIG without hardcoded selectors.
    The browser agent must discover controls through the rendered website.
    """

    def plan(
        self,
        pig: ProductIntentGraph,
        persona: Persona,
        goal: str,
        max_steps: int = 20,
        max_time_seconds: int = 120,
        max_model_cost_usd: float = 0.50,
    ) -> JourneyPlan:
        """Generate a JourneyPlan from the PIG and persona."""
        assumptions: list[str] = []
        candidate_actions: list[PlannedAction] = []

        pages = pig.subgraph(NodeType.PAGE)
        actions = pig.subgraph(NodeType.ACTION)
        features = pig.subgraph(NodeType.FEATURE)

        assumptions.append(f"Application has {len(pages)} observed page(s)")
        assumptions.append(f"Application has {len(actions)} observed action(s)")
        assumptions.append(f"Application has {len(features)} observed feature(s)")

        for page in pages:
            candidate_actions.append(PlannedAction(
                description=f"Navigate to {page.label}",
                semantic_target=page.label,
                action_type="navigate",
                expected_outcome=f"Page {page.label} loads with content",
            ))

        for action in actions:
            label = action.label
            if label.startswith("click:"):
                target = label[6:]
                candidate_actions.append(PlannedAction(
                    description=f"Click on '{target}'",
                    semantic_target=target,
                    action_type="click",
                    expected_outcome=f"Action '{target}' produces visible feedback",
                ))
            elif label.startswith("input:"):
                target = label[6:]
                candidate_actions.append(PlannedAction(
                    description=f"Fill input '{target}'",
                    semantic_target=target,
                    action_type="type",
                    expected_outcome=f"Input '{target}' accepts text",
                ))
            elif label.startswith("navigate:"):
                target = label[9:]
                candidate_actions.append(PlannedAction(
                    description=f"Follow link to '{target}'",
                    semantic_target=target,
                    action_type="navigate",
                    expected_outcome=f"Navigate to '{target}'",
                ))

        for feature in features:
            if "discount" in feature.payload.get("category", "").lower():
                assumptions.append(f"Discount feature observed: {feature.label}")

        recovery_actions = [
            PlannedAction(
                description="Use browser back if unexpected page appears",
                action_type="back",
                expected_outcome="Return to previous page",
            ),
            PlannedAction(
                description="Re-read page content if state is unclear",
                action_type="observe",
                expected_outcome="Understand current page state",
            ),
        ]

        success_condition = "Goal achieved: " + goal
        abandonment_condition = " or ".join(persona.abandonment_conditions) if persona.abandonment_conditions else "max steps exceeded"

        return JourneyPlan(
            persona_id=persona.persona_id,
            goal=goal,
            assumptions=assumptions,
            starting_state="start at base URL",
            candidate_actions=candidate_actions,
            recovery_actions=recovery_actions,
            success_condition=success_condition,
            abandonment_condition=abandonment_condition,
            max_steps=max_steps,
            max_time_seconds=max_time_seconds,
            max_model_cost_usd=max_model_cost_usd,
        )
