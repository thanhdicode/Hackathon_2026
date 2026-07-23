"""Product Intent Graph package.

Provides graph construction, query, and freshness tracking for the
Product Intent Graph — AutoQA's representation of product understanding.
"""

from autoqa_pig.graph import IntentGraph, GraphQuery, GraphFreshness

__all__ = ["IntentGraph", "GraphQuery", "GraphFreshness"]
