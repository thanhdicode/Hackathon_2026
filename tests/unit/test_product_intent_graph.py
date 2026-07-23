"""Tests for Product Intent Graph builder."""

from __future__ import annotations

from autoqa_product_intent_graph.builder import ProductIntentGraphBuilder
from autoqa_product_intent_graph.models import NodeType, Relationship


def test_observed_features_enter_pig():
    """Observed features from DOM should enter the Product Intent Graph."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(
        base_url="http://localhost:3000",
        dom_snapshots=[
            {
                "url": "http://localhost:3000",
                "elements": [
                    {"tag": "button", "text": "Add to Cart", "testid": "add-p1"},
                    {"tag": "button", "text": "Add to Cart", "testid": "add-p2"},
                    {"tag": "a", "text": "Checkout", "href": "/checkout"},
                    {"tag": "input", "type": "text", "name": "coupon", "placeholder": "Enter coupon"},
                    {"tag": "span", "text": "Apply coupon SAVE10 for 10% discount"},
                ],
            }
        ],
        observations=[
            {"url": "http://localhost:3000", "title": "Shop"},
        ],
        business_invariants=[
            {"description": "discount = subtotal * 0.10", "check_expression": "discount == round(subtotal * 0.10)"},
        ],
    )

    product_nodes = pig.subgraph(NodeType.PRODUCT)
    assert len(product_nodes) == 1

    page_nodes = pig.subgraph(NodeType.PAGE)
    assert len(page_nodes) >= 1

    action_nodes = pig.subgraph(NodeType.ACTION)
    assert len(action_nodes) >= 3

    feature_nodes = pig.subgraph(NodeType.FEATURE)
    assert len(feature_nodes) >= 1
    assert "discount" in feature_nodes[0].payload.get("category", "").lower()

    rule_nodes = pig.subgraph(NodeType.BUSINESS_RULE)
    assert len(rule_nodes) == 1


def test_unsupported_feature_assumptions_rejected():
    """The builder should not invent capabilities that were not observed."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(
        base_url="http://localhost:3000",
        dom_snapshots=[],
        observations=[],
    )

    assert len(pig.subgraph(NodeType.ACTION)) == 0
    assert len(pig.subgraph(NodeType.FEATURE)) == 0
    assert len(pig.subgraph(NodeType.PRODUCT)) == 1


def test_evidence_lineage_preserved():
    """Every node and edge should have evidence refs, producer, and provenance."""
    builder = ProductIntentGraphBuilder(run_id="test")
    pig = builder.build(
        base_url="http://localhost:3000",
        dom_snapshots=[
            {
                "url": "http://localhost:3000",
                "elements": [
                    {"tag": "button", "text": "Buy Now", "testid": "buy-btn"},
                ],
            }
        ],
    )

    for node in pig.nodes:
        if node.node_type != NodeType.PRODUCT:
            assert len(node.evidence_refs) > 0, f"Node {node.label} has no evidence"
            assert node.producer != ""
            assert node.provenance is not None

    for edge in pig.edges:
        assert len(edge.evidence_refs) > 0, f"Edge {edge.edge_id} has no evidence"
        assert edge.producer != ""
        assert edge.provenance is not None
