from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id, now_utc


class NodeType(str, Enum):
    PRODUCT = "product"
    PAGE = "page"
    FEATURE = "feature"
    USER_ROLE = "user_role"
    USER_GOAL = "user_goal"
    ACTION = "action"
    BUSINESS_ENTITY = "business_entity"
    BUSINESS_RULE = "business_rule"
    EXPECTED_OUTCOME = "expected_outcome"
    ERROR_STATE = "error_state"
    RECOVERY_PATH = "recovery_path"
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
    EXPOSES_FEATURE = "exposes_feature"
    PURSUES_GOAL = "pursues_goal"
    GOAL_USES_FEATURE = "goal_uses_feature"
    FEATURE_ON_PAGE = "feature_on_page"
    PAGE_PERMITS_ACTION = "page_permits_action"
    ACTION_CHANGES_ENTITY = "action_changes_entity"
    RULE_CONSTRAINS_OUTCOME = "rule_constrains_outcome"
    ERROR_BLOCKS_GOAL = "error_blocks_goal"
    RECOVERY_RESOLVES_ERROR = "recovery_resolves_error"
    HAS_GOAL = "has_goal"
    HAS_INTENT = "has_intent"
    HAS_JOURNEY = "has_journey"
    HAS_STEP = "has_step"
    REQUIRES = "requires"
    VIOLATES = "violates"
    IMPLEMENTS = "implements"
    CALLS = "calls"


class EvidenceProvenance(str, Enum):
    OBSERVED = "observed"
    INFERRED = "inferred"
    DETERMINISTIC = "deterministic"


class Node(BaseModel):
    node_id: str = Field(default_factory=lambda: gen_id("node"))
    node_type: NodeType
    label: str
    payload: dict[str, Any] = {}
    evidence_refs: list[str] = []
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    producer: str = ""
    timestamp: str = Field(default_factory=lambda: now_utc().isoformat())
    provenance: EvidenceProvenance = EvidenceProvenance.OBSERVED


class Edge(BaseModel):
    edge_id: str = Field(default_factory=lambda: gen_id("edge"))
    source_id: str
    target_id: str
    relationship: Relationship
    evidence_refs: list[str] = []
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    producer: str = ""
    timestamp: str = Field(default_factory=lambda: now_utc().isoformat())
    provenance: EvidenceProvenance = EvidenceProvenance.OBSERVED


class ProductIntentGraph(BaseModel):
    graph_id: str = Field(default_factory=lambda: gen_id("pig"))
    nodes: list[Node] = []
    edges: list[Edge] = []
    assumptions: list[str] = []

    def add_node(self, node: Node) -> str:
        self.nodes.append(node)
        return node.node_id

    def add_edge(self, edge: Edge) -> str:
        self.edges.append(edge)
        return edge.edge_id

    def subgraph(self, node_type: NodeType) -> list[Node]:
        return [n for n in self.nodes if n.node_type == node_type]

    def find_node(self, label: str, node_type: NodeType | None = None) -> Node | None:
        for n in self.nodes:
            if n.label == label and (node_type is None or n.node_type == node_type):
                return n
        return None

    def to_dict(self) -> dict[str, Any]:
        return self.model_dump()
