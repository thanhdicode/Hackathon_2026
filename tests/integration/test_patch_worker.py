"""Integration test: patch worker → changed source."""

import asyncio
import subprocess
import sys
from pathlib import Path

from autoqa_contracts.models import ReproductionResult
from autoqa_patch.local_patch_adapter import LocalPatchAdapter
from autoqa_patch.patch_models import DiagnosisResult, PatchRequest


def test_patch_worker_modifies_source() -> None:
    repo_root = Path(__file__).resolve().parent.parent.parent
    demo_path = str(repo_root / "fixtures" / "demo-app")

    # Restore buggy state
    subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "restore_fixture.py"), "buggy"],
        check=True,
        capture_output=True,
    )

    try:
        adapter = LocalPatchAdapter(repository_path=demo_path)
        repro = ReproductionResult(
            run_id="r1",
            producer="test",
            reproduced=True,
            deterministic_assertion="assert discount == 20000",
            expected_behavior="discount = subtotal * 0.10",
            bounded_scope="src/lib/pricing.ts",
            source_candidate_ids=["c1"],
            sha256="abc",
        )
        diagnosis = DiagnosisResult(
            diagnosis_id="d1",
            root_causes=["fixed amount"],
            recommended_patch_scope="src/lib/pricing.ts",
        )
        request = PatchRequest(
            request_id="p1",
            reproduction=repro,
            diagnosis=diagnosis,
            scope="src/lib/pricing.ts",
        )
        result = asyncio.run(adapter.create_patch(request))
        assert result.applied

        # Verify the file was actually changed
        pricing = Path(demo_path) / "src" / "lib" / "pricing.ts"
        content = pricing.read_text(encoding="utf-8")
        assert "Math.round(subtotalVnd * COUPON_DISCOUNT_RATE)" in content
        assert "10000" not in content.split("discountVnd")[1].split(";")[0]
    finally:
        # Restore buggy state
        subprocess.run(
            [sys.executable, str(repo_root / "scripts" / "restore_fixture.py"), "buggy"],
            check=True,
            capture_output=True,
        )
