"""Product Intent Graph data structure and query interface."""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field

from autoqa_product_model.intent import IntentEdge, IntentNode, ProductIntent


class GraphFreshness(BaseModel):
    """Tracks when the graph was last built and its status."""

    graph_id: str
    built_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    source_commit: str = ""
    node_count: int = 0
    edge_count: int = 0
    is_stale: bool = False
    status: str = "FRESH"

    def mark_stale(self, reason: str = "") -> None:
        self.is_stale = True
        self.status = f"STALE: {reason}" if reason else "STALE"


class GraphQuery:
    """Scoped query interface for the Product Intent Graph.

    Prevents agents from loading the entire graph into context.
    """

    def __init__(self, graph: "IntentGraph"):
        self._graph = graph

    def find_personas(self) -> list[IntentNode]:
        return self._graph._intent.find_nodes("persona")

    def find_goals_for_persona(self, persona_id: str) -> list[IntentNode]:
        """Find goals pursued by a persona."""
        goal_ids = [
            e.target_id
            for e in self._graph._intent.edges
            if e.source_id == persona_id and e.edge_type == "pursues"
        ]
        return [n for n in self._graph._intent.nodes if n.node_id in goal_ids]

    def find_journeys_for_goal(self, goal_id: str) -> list[IntentNode]:
        """Find journeys contained in a goal."""
        journey_ids = [
            e.target_id
            for e in self._graph._intent.edges
            if e.source_id == goal_id and e.edge_type == "contains"
        ]
        return [n for n in self._graph._intent.nodes if n.node_id in journey_ids]

    def find_invariants_for_journey(self, journey_id: str) -> list[IntentNode]:
        """Find invariants guarding a journey."""
        inv_ids = [
            e.target_id
            for e in self._graph._intent.edges
            if e.source_id == journey_id and e.edge_type == "guarded_by"
        ]
        return [n for n in self._graph._intent.nodes if n.node_id in inv_ids]


class IntentGraph:
    """Product Intent Graph with freshness tracking and scoped queries."""

    def __init__(self):
        self._intent: ProductIntent = ProductIntent()
        self._freshness: GraphFreshness = GraphFreshness(graph_id=str(uuid4()))

    @property
    def freshness(self) -> GraphFreshness:
        return self._freshness

    @property
    def intent(self) -> ProductIntent:
        return self._intent

    def add_node(self, node: IntentNode) -> None:
        self._intent.add_node(node)
        self._freshness.node_count = len(self._intent.nodes)

    def add_edge(self, edge: IntentEdge) -> None:
        self._intent.add_edge(edge)
        self._freshness.edge_count = len(self._intent.edges)

    def query(self) -> GraphQuery:
        """Return a scoped query interface. Prevents loading the full graph."""
        return GraphQuery(self)

    def is_fresh(self, max_age_seconds: int = 3600) -> bool:
        """Check if the graph is fresh within the given time window."""
        if self._freshness.is_stale:
            return False
        age = (datetime.now(timezone.utc) - self._freshness.built_at).total_seconds()
        return age <= max_age_seconds
