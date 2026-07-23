"use client";

import { useState, useEffect } from "react";

interface RunStatus {
  run_id: string;
  status: string;
  bug_detected: boolean;
  reproduction_confirmed: boolean;
  top_candidate_file: string;
  patch_applied: boolean;
  build_passed: boolean;
  browser_retest_passed: boolean;
  acceptance_gate_passed: boolean;
  before_values: { subtotal: number; discount: number; total: number };
  after_values: { subtotal: number; discount: number; total: number };
  errors: string[];
}

interface RunEvent {
  phase: string;
  timestamp: string;
}

function formatVnd(amount: number): string {
  return new Intl.NumberFormat("vi-VN").format(amount) + " VND";
}

export default function HomePage() {
  const [run, setRun] = useState<RunStatus | null>(null);
  const [events, setEvents] = useState<RunEvent[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const pollRun = async (runId: string) => {
    try {
      const res = await fetch(`http://localhost:8000/api/runs/${runId}`);
      if (!res.ok) return;
      const data = await res.json();
      setRun(data);
      if (data.status === "RUNNING") {
        setTimeout(() => pollRun(runId), 2000);
      }
      const evRes = await fetch(`http://localhost:8000/api/runs/${runId}/events`);
      if (evRes.ok) {
        const evData = await evRes.json();
        setEvents(evData.events || []);
      }
    } catch {
      // API not running — use sample fixture
    }
  };

  const startRun = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch("http://localhost:8000/api/runs", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          repository_path: "fixtures/demo-app",
          journey_id: "hero-checkout-save10",
          approve_patch: true,
        }),
      });
      if (!res.ok) {
        setError("Failed to start run");
        setLoading(false);
        return;
      }
      const data = await res.json();
      setLoading(false);
      pollRun(data.run_id);
    } catch {
      setError("Control plane not running — showing sample data");
      setLoading(false);
      setRun({
        run_id: "sample-run",
        status: "VERTICAL_SLICE_READY",
        bug_detected: true,
        reproduction_confirmed: true,
        top_candidate_file: "src/lib/pricing.ts",
        patch_applied: true,
        build_passed: true,
        browser_retest_passed: true,
        acceptance_gate_passed: true,
        before_values: { subtotal: 200000, discount: 10000, total: 190000 },
        after_values: { subtotal: 200000, discount: 20000, total: 180000 },
        errors: [],
      });
      setEvents([
        { phase: "INGEST", timestamp: "2026-07-23T10:00:00Z" },
        { phase: "EXECUTE_BROWSER", timestamp: "2026-07-23T10:00:05Z" },
        { phase: "REPRODUCE_BUG", timestamp: "2026-07-23T10:00:15Z" },
        { phase: "LOCALIZE_SOURCE", timestamp: "2026-07-23T10:00:20Z" },
        { phase: "APPLY_PATCH", timestamp: "2026-07-23T10:00:25Z" },
        { phase: "VERIFY", timestamp: "2026-07-23T10:00:35Z" },
        { phase: "COMPLETE", timestamp: "2026-07-23T10:00:45Z" },
      ]);
    }
  };

  return (
    <main className="p-8">
      <h1 className="text-2xl font-bold">AutoQA Closed-Loop Product Tester</h1>
      <p className="mt-2 text-slate-600">
        Hero Demo: SAVE10 coupon checkout — detects and fixes incorrect discount calculation.
      </p>

      <div className="mt-6">
        <button
          className="px-6 py-3 bg-blue-600 text-white rounded hover:bg-blue-700"
          onClick={startRun}
          disabled={loading}
        >
          {loading ? "Starting..." : "Start Hero Demo Run"}
        </button>
        {error && <p className="mt-2 text-amber-600 text-sm">{error}</p>}
      </div>

      {run && (
        <div className="mt-8 space-y-6">
          {/* Run Status */}
          <div className="bg-white border rounded-lg p-4">
            <h2 className="text-lg font-semibold mb-3">Run Status</h2>
            <div className="grid grid-cols-2 gap-3 text-sm">
              <div>
                <span className="text-slate-500">Run ID:</span>{" "}
                <span className="font-mono">{run.run_id}</span>
              </div>
              <div>
                <span className="text-slate-500">Status:</span>{" "}
                <span className={`font-semibold ${run.status === "VERTICAL_SLICE_READY" ? "text-green-600" : "text-amber-600"}`}>
                  {run.status}
                </span>
              </div>
              <div>
                <span className="text-slate-500">Bug Detected:</span>{" "}
                <span>{run.bug_detected ? "Yes" : "No"}</span>
              </div>
              <div>
                <span className="text-slate-500">Reproduced:</span>{" "}
                <span>{run.reproduction_confirmed ? "Yes" : "No"}</span>
              </div>
              <div>
                <span className="text-slate-500">Top Candidate:</span>{" "}
                <span className="font-mono">{run.top_candidate_file}</span>
              </div>
              <div>
                <span className="text-slate-500">Patch Applied:</span>{" "}
                <span>{run.patch_applied ? "Yes" : "No"}</span>
              </div>
              <div>
                <span className="text-slate-500">Build Passed:</span>{" "}
                <span>{run.build_passed ? "Yes" : "No"}</span>
              </div>
              <div>
                <span className="text-slate-500">Browser Retest:</span>{" "}
                <span>{run.browser_retest_passed ? "Yes" : "No"}</span>
              </div>
              <div>
                <span className="text-slate-500">Acceptance Gate:</span>{" "}
                <span>{run.acceptance_gate_passed ? "Passed" : "Failed"}</span>
              </div>
            </div>
          </div>

          {/* Before/After Comparison */}
          <div className="bg-white border rounded-lg p-4">
            <h2 className="text-lg font-semibold mb-3">Before / After</h2>
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center">
                <div className="text-sm text-slate-500">Subtotal</div>
                <div className="font-semibold mt-1">{formatVnd(run.before_values?.subtotal || 0)}</div>
                <div className="text-xs text-slate-400 mt-1">→ {formatVnd(run.after_values?.subtotal || 0)}</div>
              </div>
              <div className="text-center">
                <div className="text-sm text-slate-500">Discount</div>
                <div className="font-semibold mt-1 text-red-600">{formatVnd(run.before_values?.discount || 0)}</div>
                <div className="text-xs text-green-600 mt-1">→ {formatVnd(run.after_values?.discount || 0)}</div>
              </div>
              <div className="text-center">
                <div className="text-sm text-slate-500">Total</div>
                <div className="font-semibold mt-1 text-red-600">{formatVnd(run.before_values?.total || 0)}</div>
                <div className="text-xs text-green-600 mt-1">→ {formatVnd(run.after_values?.total || 0)}</div>
              </div>
            </div>
            <div className="mt-4 text-center text-sm">
              <span className="text-slate-500">Before: </span>
              <span className="font-semibold text-red-600">{formatVnd(run.before_values?.total || 0)}</span>
              <span className="text-slate-400 mx-2">|</span>
              <span className="text-slate-500">After: </span>
              <span className="font-semibold text-green-600">{formatVnd(run.after_values?.total || 0)}</span>
            </div>
          </div>

          {/* Timeline */}
          {events.length > 0 && (
            <div className="bg-white border rounded-lg p-4">
              <h2 className="text-lg font-semibold mb-3">State Transitions</h2>
              <div className="space-y-2">
                {events.map((ev, i) => (
                  <div key={i} className="flex items-center gap-3 text-sm">
                    <span className="text-slate-400 text-xs">{new Date(ev.timestamp).toLocaleTimeString()}</span>
                    <span className="font-mono font-semibold">{ev.phase}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Errors */}
          {run.errors && run.errors.length > 0 && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4">
              <h2 className="text-lg font-semibold text-red-700 mb-2">Errors</h2>
              <ul className="text-sm text-red-600 list-disc list-inside">
                {run.errors.map((e, i) => (
                  <li key={i}>{e}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </main>
  );
}
