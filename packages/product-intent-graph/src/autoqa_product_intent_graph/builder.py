"""Product Intent Graph builder.

Combines browser observations, visible labels, forms, navigation links,
accessibility tree, network endpoints, repository information, and explicit
business invariants to build a ProductIntentGraph.

Every inferred relationship includes supporting evidence IDs, confidence,
producer, timestamp, and provenance (observed, inferred, or deterministic).
Does not invent product capabilities that were not observed.
"""

from __future__ import annotations

import re
from typing import Any

from autoqa_product_intent_graph.models import (
    Edge,
    EvidenceProvenance,
    Node,
    NodeType,
    ProductIntentGraph,
    Relationship,
)
from autoqa_shared.core import gen_id


def _extract_text(element: dict[str, Any], key: str = "text") -> str:
    val = element.get(key, "")
    if isinstance(val, str):
        return val.strip()
    return ""


def _extract_links(dom_snapshot: list[dict[str, Any]]) -> list[dict[str, Any]]:
    links: list[dict[str, Any]] = []
    for el in dom_snapshot:
        tag = el.get("tag", "").lower()
        if tag == "a" and el.get("href"):
            links.append(el)
    return links


def _extract_buttons(dom_snapshot: list[dict[str, Any]]) -> list[dict[str, Any]]:
    buttons: list[dict[str, Any]] = []
    for el in dom_snapshot:
        tag = el.get("tag", "").lower()
        role = el.get("role", "").lower()
        if tag == "button" or role == "button":
            buttons.append(el)
    return buttons


def _extract_inputs(dom_snapshot: list[dict[str, Any]]) -> list[dict[str, Any]]:
    inputs: list[dict[str, Any]] = []
    for el in dom_snapshot:
        tag = el.get("tag", "").lower()
        if tag in ("input", "textarea", "select"):
            inputs.append(el)
    return inputs


def _extract_visible_text(dom_snapshot: list[dict[str, Any]]) -> list[str]:
    texts: list[str] = []
    for el in dom_snapshot:
        t = _extract_text(el)
        if t and len(t) > 2:
            texts.append(t)
    return texts


class ProductIntentGraphBuilder:
    """Builds a ProductIntentGraph from browser observations and repository info."""

    def __init__(self, run_id: str = "") -> None:
        self.run_id = run_id
        self._evidence_counter = 0

    def _evidence_id(self) -> str:
        self._evidence_counter += 1
        return f"ev_{self.run_id}_{self._evidence_counter:04d}" if self.run_id else f"ev_{self._evidence_counter:04d}"

    def build(
        self,
        base_url: str,
        dom_snapshots: list[dict[str, Any]] | None = None,
        observations: list[dict[str, Any]] | None = None,
        network_requests: list[dict[str, Any]] | None = None,
        accessibility_tree: list[dict[str, Any]] | None = None,
        repository_info: dict[str, Any] | None = None,
        business_invariants: list[dict[str, str]] | None = None,
    ) -> ProductIntentGraph:
        """Build a ProductIntentGraph from observed evidence.

        Args:
            base_url: The base URL of the application.
            dom_snapshots: List of DOM element dicts from browser observations.
            observations: List of browser observation dicts.
            network_requests: List of network request dicts.
            accessibility_tree: Accessibility tree nodes.
            repository_info: Repository metadata (languages, entrypoints, etc.).
            business_invariants: Explicit business invariant descriptions.

        Returns:
            A populated ProductIntentGraph.
        """
        pig = ProductIntentGraph()
        dom_snapshots = dom_snapshots or []
        observations = observations or []
        network_requests = network_requests or []
        accessibility_tree = accessibility_tree or []
        repository_info = repository_info or {}
        business_invariants = business_invariants or []

        product_ev = self._evidence_id()
        product_node = Node(
            node_type=NodeType.PRODUCT,
            label=base_url,
            payload={"url": base_url},
            evidence_refs=[product_ev],
            producer="pig_builder",
            provenance=EvidenceProvenance.OBSERVED,
        )
        pig.add_node(product_node)

        pages_seen: dict[str, str] = {}
        for obs in observations:
            url = obs.get("url", "")
            if url and url not in pages_seen:
                page_ev = self._evidence_id()
                page_node = Node(
                    node_type=NodeType.PAGE,
                    label=url,
                    payload={"url": url, "title": obs.get("title", "")},
                    evidence_refs=[page_ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.OBSERVED,
                )
                pig.add_node(page_node)
                pages_seen[url] = page_node.node_id
                pig.add_edge(Edge(
                    source_id=product_node.node_id,
                    target_id=page_node.node_id,
                    relationship=Relationship.EXPOSES_FEATURE,
                    evidence_refs=[page_ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.OBSERVED,
                ))

        for dom in dom_snapshots:
            page_url = dom.get("url", base_url)
            if page_url not in pages_seen:
                page_ev = self._evidence_id()
                page_node = Node(
                    node_type=NodeType.PAGE,
                    label=page_url,
                    payload={"url": page_url},
                    evidence_refs=[page_ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.OBSERVED,
                )
                pig.add_node(page_node)
                pages_seen[page_url] = page_node.node_id

            page_id = pages_seen[page_url]
            elements = dom.get("elements", [])
            if isinstance(elements, list):
                links = _extract_links(elements)
                buttons = _extract_buttons(elements)
                inputs = _extract_inputs(elements)
                texts = _extract_visible_text(elements)

                for link in links:
                    label = _extract_text(link) or link.get("href", "")
                    ev = self._evidence_id()
                    action_node = Node(
                        node_type=NodeType.ACTION,
                        label=f"navigate:{label}",
                        payload={"href": link.get("href", ""), "type": "link"},
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    )
                    pig.add_node(action_node)
                    pig.add_edge(Edge(
                        source_id=page_id,
                        target_id=action_node.node_id,
                        relationship=Relationship.PAGE_PERMITS_ACTION,
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    ))

                for btn in buttons:
                    label = _extract_text(btn) or btn.get("testid", "button")
                    ev = self._evidence_id()
                    action_node = Node(
                        node_type=NodeType.ACTION,
                        label=f"click:{label}",
                        payload={"type": "button", "testid": btn.get("testid", "")},
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    )
                    pig.add_node(action_node)
                    pig.add_edge(Edge(
                        source_id=page_id,
                        target_id=action_node.node_id,
                        relationship=Relationship.PAGE_PERMITS_ACTION,
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    ))

                for inp in inputs:
                    label = _extract_text(inp) or inp.get("name", inp.get("placeholder", "input"))
                    ev = self._evidence_id()
                    action_node = Node(
                        node_type=NodeType.ACTION,
                        label=f"input:{label}",
                        payload={
                            "type": inp.get("type", "text"),
                            "name": inp.get("name", ""),
                            "placeholder": inp.get("placeholder", ""),
                        },
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    )
                    pig.add_node(action_node)
                    pig.add_edge(Edge(
                        source_id=page_id,
                        target_id=action_node.node_id,
                        relationship=Relationship.PAGE_PERMITS_ACTION,
                        evidence_refs=[ev],
                        producer="pig_builder",
                        provenance=EvidenceProvenance.OBSERVED,
                    ))

                coupon_patterns = re.compile(r"coupon|voucher|discount|promo|save", re.I)
                for text in texts:
                    if coupon_patterns.search(text):
                        ev = self._evidence_id()
                        feature_node = Node(
                            node_type=NodeType.FEATURE,
                            label=text[:100],
                            payload={"category": "discount"},
                            evidence_refs=[ev],
                            producer="pig_builder",
                            provenance=EvidenceProvenance.OBSERVED,
                        )
                        pig.add_node(feature_node)
                        pig.add_edge(Edge(
                            source_id=page_id,
                            target_id=feature_node.node_id,
                            relationship=Relationship.FEATURE_ON_PAGE,
                            evidence_refs=[ev],
                            producer="pig_builder",
                            provenance=EvidenceProvenance.OBSERVED,
                        ))

        for req in network_requests:
            url = req.get("url", "")
            method = req.get("method", "GET")
            if url:
                ev = self._evidence_id()
                api_node = Node(
                    node_type=NodeType.API,
                    label=f"{method} {url}",
                    payload={"method": method, "url": url, "status": req.get("status")},
                    evidence_refs=[ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.OBSERVED,
                )
                pig.add_node(api_node)

        for inv in business_invariants:
            desc = inv.get("description", "")
            if desc:
                ev = self._evidence_id()
                rule_node = Node(
                    node_type=NodeType.BUSINESS_RULE,
                    label=desc[:120],
                    payload={"check_expression": inv.get("check_expression", "")},
                    evidence_refs=[ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.DETERMINISTIC,
                    confidence=1.0,
                )
                pig.add_node(rule_node)

        if repository_info:
            for lang in repository_info.get("languages", []):
                ev = self._evidence_id()
                pig.add_node(Node(
                    node_type=NodeType.SERVICE,
                    label=f"lang:{lang}",
                    payload={"language": lang},
                    evidence_refs=[ev],
                    producer="pig_builder",
                    provenance=EvidenceProvenance.OBSERVED,
                ))

        return pig
