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
  persona_name?: string;
  pig_node_count?: number;
  pig_edge_count?: number;
  plan_action_count?: number;
  browser_session_status?: string;
  functional_verdict?: string;
  ux_issue_count?: number;
  rejected_injections?: number;
  replay_compiled?: boolean;
  duration_seconds?: number;
  scenario?: string;
  execution_mode?: string;
  browser_engine?: string;
  model_provider?: string;
  code_agent_engine?: string;
  real_model_invoked?: boolean;
  fallback_used?: boolean;
}

interface RunEvent {
  phase: string;
  timestamp: string;
  message?: string;
}

function formatVnd(amount: number): string {
  return new Intl.NumberFormat("vi-VN").format(amount) + " VND";
}

function trustBadge(label: string, kind: "ai_obs" | "ai_inf" | "det" | "human") {
  const colors: Record<string, string> = {
    ai_obs: "bg-blue-100 text-blue-700",
    ai_inf: "bg-purple-100 text-purple-700",
    det: "bg-green-100 text-green-700",
    human: "bg-amber-100 text-amber-700",
  };
  const labels: Record<string, string> = {
    ai_obs: "AI Observation",
    ai_inf: "AI Inference",
    det: "Deterministic Fact",
    human: "Human Approval",
  };
  return (
    <span className={`inline-block px-2 py-0.5 rounded text-xs font-medium ${colors[kind]}`}>
      {labels[kind]}
    </span>
  );
}

export default function HomePage() {
  const [run, setRun] = useState<RunStatus | null>(null);
  const [events, setEvents] = useState<RunEvent[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [scenario, setScenario] = useState<string>("coupon-buggy");
  const [mode, setMode] = useState<string>("fallback");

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
          scenario: scenario,
          mode: mode,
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
        status: "HACKATHON_MVP_BLOCKED_BY_CREDENTIAL",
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
        persona_name: "First-time value-conscious customer",
        pig_node_count: 28,
        pig_edge_count: 35,
        plan_action_count: 12,
        browser_session_status: "BLOCKED_BY_MODEL_CREDENTIAL",
        functional_verdict: "FAIL",
        ux_issue_count: 2,
        rejected_injections: 0,
        replay_compiled: true,
        duration_seconds: 45.3,
        scenario: scenario,
        execution_mode: mode,
        browser_engine: mode === "credentialed" ? "browser-use" : "playwright-fallback",
        model_provider: "none",
        code_agent_engine: mode === "credentialed" ? "openhands" : "restricted-local",
        real_model_invoked: false,
        fallback_used: true,
      });
      setEvents([
        { phase: "PIG", timestamp: "2026-07-23T10:00:02Z", message: "Building Product Intent Graph" },
        { phase: "PERSONA", timestamp: "2026-07-23T10:00:05Z", message: "Selected Persona A" },
        { phase: "PLAN", timestamp: "2026-07-23T10:00:08Z", message: "Generated journey plan" },
        { phase: "BROWSER", timestamp: "2026-07-23T10:00:10Z", message: "browser-use blocked by credential, using Playwright fallback" },
        { phase: "JUDGE", timestamp: "2026-07-23T10:00:20Z", message: "FunctionalJudge: FAIL (deterministic)" },
        { phase: "REPLAY", timestamp: "2026-07-23T10:00:25Z", message: "Compiled deterministic replay spec" },
        { phase: "REPRODUCE", timestamp: "2026-07-23T10:00:30Z", message: "Bug reproduced with Playwright" },
        { phase: "LOCALIZE", timestamp: "2026-07-23T10:00:35Z", message: "Top candidate: src/lib/pricing.ts" },
        { phase: "PATCH", timestamp: "2026-07-23T10:00:40Z", message: "Restricted patch applied" },
        { phase: "VERIFY", timestamp: "2026-07-23T10:00:45Z", message: "Verification passed" },
      ]);
    }
  };

  return (
    <main className="p-8 max-w-6xl mx-auto">
      <h1 className="text-2xl font-bold">AutoQA Closed-Loop Product Tester</h1>
      <p className="mt-2 text-slate-600">
        Human Web Evaluator: Autonomous browser exploration → defect detection → deterministic replay → repair.
      </p>

      <div className="mt-6 flex gap-4 items-center">
        <select
          className="px-3 py-2 border rounded text-sm"
          value={scenario}
          onChange={(e) => setScenario(e.target.value)}
        >
          <option value="coupon-buggy">Coupon Discount Bug</option>
          <option value="quantity-buggy">Cart Quantity Bug</option>
        </select>
        <select
          className="px-3 py-2 border rounded text-sm"
          value={mode}
          onChange={(e) => setMode(e.target.value)}
        >
          <option value="fallback">Fallback (Playwright)</option>
          <option value="credentialed">Credentialed (browser-use + OpenHands)</option>
        </select>
        <button
          className="px-6 py-3 bg-blue-600 text-white rounded hover:bg-blue-700"
          onClick={startRun}
          disabled={loading}
        >
          {loading ? "Starting..." : "Start Human Web Demo"}
        </button>
        {error && <p className="mt-2 text-amber-600 text-sm self-center">{error}</p>}
      </div>

      {run && (
        <div className="mt-8 space-y-6">
          {/* Persona and Goal */}
          {run.persona_name && (
            <div className="bg-white border rounded-lg p-4">
              <div className="flex items-center gap-2 mb-3">
                <h2 className="text-lg font-semibold">Persona & Goal</h2>
                {trustBadge("persona", "ai_inf")}
              </div>
              <div className="text-sm space-y-1">
                <div><span className="text-slate-500">Persona:</span> <span className="font-medium">{run.persona_name}</span></div>
                <div><span className="text-slate-500">Goal:</span> Purchase products with SAVE10 coupon and verify discount</div>
                <div><span className="text-slate-500">Browser session:</span> <span className="font-mono">{run.browser_session_status}</span></div>
              </div>
            </div>
          )}

          {/* Product Intent Graph */}
          {run.pig_node_count !== undefined && (
            <div className="bg-white border rounded-lg p-4">
              <div className="flex items-center gap-2 mb-3">
                <h2 className="text-lg font-semibold">Product Intent Graph</h2>
                {trustBadge("graph", "ai_obs")}
              </div>
              <div className="grid grid-cols-3 gap-4 text-sm">
                <div className="text-center">
                  <div className="text-2xl font-bold">{run.pig_node_count}</div>
                  <div className="text-slate-500">Nodes</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold">{run.pig_edge_count}</div>
                  <div className="text-slate-500">Edges</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold">{run.plan_action_count}</div>
                  <div className="text-slate-500">Planned Actions</div>
                </div>
              </div>
            </div>
          )}

          {/* Run Status */}
          <div className="bg-white border rounded-lg p-4">
            <div className="flex items-center gap-2 mb-3">
              <h2 className="text-lg font-semibold">Run Status</h2>
              {trustBadge("status", "det")}
            </div>
            <div className="grid grid-cols-2 gap-3 text-sm">
              <div>
                <span className="text-slate-500">Run ID:</span>{" "}
                <span className="font-mono">{run.run_id}</span>
              </div>
              <div>
                <span className="text-slate-500">Status:</span>{" "}
                <span className={`font-semibold ${run.status === "COMPLETE" ? "text-green-600" : "text-amber-600"}`}>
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
              {run.duration_seconds !== undefined && (
                <div>
                  <span className="text-slate-500">Duration:</span>{" "}
                  <span>{run.duration_seconds.toFixed(1)}s</span>
                </div>
              )}
            </div>
          </div>

          {/* Execution Metadata */}
          {run.execution_mode && (
            <div className="bg-white border rounded-lg p-4">
              <div className="flex items-center gap-2 mb-3">
                <h2 className="text-lg font-semibold">Execution Metadata</h2>
                {trustBadge("meta", "det")}
              </div>
              <div className="grid grid-cols-2 gap-3 text-sm">
                <div>
                  <span className="text-slate-500">Scenario:</span>{" "}
                  <span className="font-mono">{run.scenario || "coupon-buggy"}</span>
                </div>
                <div>
                  <span className="text-slate-500">Mode:</span>{" "}
                  <span className={`font-semibold ${run.execution_mode === "credentialed" ? "text-green-600" : "text-amber-600"}`}>
                    {run.execution_mode}
                  </span>
                </div>
                <div>
                  <span className="text-slate-500">Browser Engine:</span>{" "}
                  <span className="font-mono">{run.browser_engine || "playwright-fallback"}</span>
                </div>
                <div>
                  <span className="text-slate-500">Code Agent:</span>{" "}
                  <span className="font-mono">{run.code_agent_engine || "restricted-local"}</span>
                </div>
                <div>
                  <span className="text-slate-500">Model Provider:</span>{" "}
                  <span className="font-mono">{run.model_provider || "none"}</span>
                </div>
                <div>
                  <span className="text-slate-500">Real Model Invoked:</span>{" "}
                  <span className={run.real_model_invoked ? "text-green-600 font-semibold" : "text-amber-600"}>
                    {run.real_model_invoked ? "Yes" : "No (fallback)"}
                  </span>
                </div>
              </div>
              {!run.real_model_invoked && (
                <div className="mt-3 p-2 bg-amber-50 border border-amber-200 rounded text-xs text-amber-700">
                  Status: HACKATHON_MVP_BLOCKED_BY_CREDENTIAL — Set AUTOQA_LLM_API_KEY and OPENHANDS_API_KEY to enable real model execution.
                </div>
              )}
            </div>
          )}

          {/* Before/After Comparison */}
          <div className="bg-white border rounded-lg p-4">
            <div className="flex items-center gap-2 mb-3">
              <h2 className="text-lg font-semibold">Before / After</h2>
              {trustBadge("values", "det")}
            </div>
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
          </div>

          {/* Judgments */}
          {(run.functional_verdict || run.ux_issue_count !== undefined) && (
            <div className="bg-white border rounded-lg p-4">
              <div className="flex items-center gap-2 mb-3">
                <h2 className="text-lg font-semibold">Judgments</h2>
                {trustBadge("judgment", "det")}
              </div>
              <div className="grid grid-cols-2 gap-4 text-sm">
                {run.functional_verdict && (
                  <div>
                    <span className="text-slate-500">Functional Verdict:</span>{" "}
                    <span className={`font-semibold ${run.functional_verdict === "PASS" ? "text-green-600" : "text-red-600"}`}>
                      {run.functional_verdict}
                    </span>
                  </div>
                )}
                {run.ux_issue_count !== undefined && (
                  <div>
                    <span className="text-slate-500">UX Issues:</span>{" "}
                    <span>{run.ux_issue_count}</span>
                  </div>
                )}
                {run.rejected_injections !== undefined && (
                  <div>
                    <span className="text-slate-500">Rejected Injections:</span>{" "}
                    <span>{run.rejected_injections}</span>
                  </div>
                )}
                {run.replay_compiled !== undefined && (
                  <div>
                    <span className="text-slate-500">Replay Compiled:</span>{" "}
                    <span>{run.replay_compiled ? "Yes" : "No"}</span>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Action Timeline */}
          {events.length > 0 && (
            <div className="bg-white border rounded-lg p-4">
              <div className="flex items-center gap-2 mb-3">
                <h2 className="text-lg font-semibold">Autonomous Action Timeline</h2>
                {trustBadge("timeline", "ai_obs")}
              </div>
              <div className="space-y-2">
                {events.map((ev, i) => (
                  <div key={i} className="flex items-start gap-3 text-sm">
                    <span className="text-slate-400 text-xs whitespace-nowrap">{new Date(ev.timestamp).toLocaleTimeString()}</span>
                    <span className="font-mono font-semibold whitespace-nowrap">{ev.phase}</span>
                    {ev.message && <span className="text-slate-600">{ev.message}</span>}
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
