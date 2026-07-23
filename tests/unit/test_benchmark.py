"""Unit tests for the MVP benchmark manifest and runner."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
MANIFEST_PATH = REPO_ROOT / "benchmarks" / "mvp" / "benchmark_manifest.json"


class TestBenchmarkManifest:
    """Tests for the benchmark manifest structure and content."""

    def test_manifest_file_exists(self):
        assert MANIFEST_PATH.exists(), "benchmark_manifest.json must exist"

    def test_manifest_has_version(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        assert "version" in data
        assert data["version"]

    def test_manifest_has_two_scenarios(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        assert len(data["scenarios"]) == 2

    def test_manifest_has_coupon_scenario(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        ids = [s["id"] for s in data["scenarios"]]
        assert "coupon-discount" in ids

    def test_manifest_has_cart_quantity_scenario(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        ids = [s["id"] for s in data["scenarios"]]
        assert "cart-quantity" in ids

    def test_scenarios_have_required_fields(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for scenario in data["scenarios"]:
            assert "id" in scenario
            assert "name" in scenario
            assert "description" in scenario
            assert "fixture_mode" in scenario
            assert "target_url" in scenario
            assert "persona" in scenario
            assert "goal" in scenario
            assert "business_invariant" in scenario
            assert "defect_category" in scenario
            assert "ground_truth_source" in scenario
            assert "reset_command" in scenario
            assert "success_criteria" in scenario
            assert "max_runtime_seconds" in scenario
            assert "max_cost_usd" in scenario

    def test_ground_truth_source_is_isolated(self):
        """Ground-truth source must have _note indicating it's for scoring only."""
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for scenario in data["scenarios"]:
            gt = scenario["ground_truth_source"]
            assert "file" in gt
            assert "symbol" in gt
            assert "_note" in gt
            assert "scoring only" in gt["_note"] or "NEVER" in gt["_note"]

    def test_coupon_scenario_ground_truth(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        coupon = [s for s in data["scenarios"] if s["id"] == "coupon-discount"][0]
        assert coupon["ground_truth_source"]["file"] == "src/lib/pricing.ts"
        assert coupon["ground_truth_source"]["symbol"] == "calculateDiscount"

    def test_cart_quantity_scenario_ground_truth(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        cart = [s for s in data["scenarios"] if s["id"] == "cart-quantity"][0]
        assert cart["ground_truth_source"]["file"] == "src/lib/cart-utils.ts"
        assert cart["ground_truth_source"]["symbol"] == "calculateCartSubtotal"

    def test_scenarios_have_different_defect_categories(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        categories = [s["defect_category"] for s in data["scenarios"]]
        assert len(set(categories)) == 2, "Each scenario must have a distinct defect category"

    def test_scenarios_have_different_fixture_modes(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        modes = [s["fixture_mode"] for s in data["scenarios"]]
        assert len(set(modes)) == 2, "Each scenario must have a distinct fixture mode"

    def test_success_criteria_fields(self):
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for scenario in data["scenarios"]:
            sc = scenario["success_criteria"]
            assert "defect_detected" in sc
            assert "reproduction_confirmed" in sc
            assert "localization_top3" in sc
            assert "patch_created" in sc
            assert "build_passed" in sc
            assert "verification_passed" in sc
            assert "regression_free" in sc


class TestBenchmarkRunner:
    """Tests for the benchmark runner script structure."""

    def test_runner_script_exists(self):
        runner = REPO_ROOT / "scripts" / "run_mvp_benchmark.py"
        assert runner.exists()

    def test_runner_has_main_function(self):
        runner = REPO_ROOT / "scripts" / "run_mvp_benchmark.py"
        content = runner.read_text(encoding="utf-8")
        assert "def main()" in content
        assert "def run_scenario" in content
        assert "def load_manifest" in content

    def test_runner_supports_scenario_filter(self):
        runner = REPO_ROOT / "scripts" / "run_mvp_benchmark.py"
        content = runner.read_text(encoding="utf-8")
        assert "--scenario" in content
        assert "--mode" in content
