from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class NodeType(str, Enum):
    PERSONA = "persona"
    GOAL = "goal"
    INTENT = "intent"
    JOURNEY = "journey"
    STEP = "step"
    INVARIANT = "invariant"
    SCREEN = "screen"
    COMPONENT = "component"
    API = "api"
    SERVICE = "service"


class Relationship(str, Enum):
    HAS_GOAL = "has_goal"
    HAS_INTENT = "has_intent"
    HAS_JOURNEY = "has_journey"
    HAS_STEP = "has_step"
    REQUIRES = "requires"
    VIOLATES = "violates"
    IMPLEMENTS = "implements"
    CALLS = "calls"


class Node(BaseModel):
    node_id: str = Field(default_factory=lambda: gen_id("node"))
    node_type: NodeType
    label: str
    payload: dict[str, Any] = {}


class Edge(BaseModel):
    edge_id: str = Field(default_factory=lambda: gen_id("edge"))
    source_id: str
    target_id: str
    relationship: Relationship
    evidence_refs: list[str] = []


class ProductIntentGraph(BaseModel):
    graph_id: str = Field(default_factory=lambda: gen_id("pig"))
    nodes: list[Node] = []
    edges: list[Edge] = []

    def add_node(self, node: Node) -> None:
        self.nodes.append(node)

    def add_edge(self, edge: Edge) -> None:
        self.edges.append(edge)

    def subgraph(self, node_type: NodeType) -> list[Node]:
        return [n for n in self.nodes if n.node_type == node_type]
