import { Loader2, SendHorizontal } from "lucide-react";
import { useState } from "react";

import { Metric } from "../components/Metric";
import { TracePanel } from "../components/TracePanel";
import { API_BASE } from "../services/api";
import type { AssistantResponse, TraceEvent } from "../types/api";

export function AssistantDashboard() {
  const [query, setQuery] = useState("Why are Coffee Powder sales dropping?");
  const [result, setResult] = useState<AssistantResponse | null>(null);
  const [liveTraces, setLiveTraces] = useState<TraceEvent[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function submit() {
    setLoading(true);
    setError("");
    setResult(null);
    setLiveTraces([]);

    const stream = new EventSource(`${API_BASE}/api/assistant/stream?query=${encodeURIComponent(query)}`);

    stream.addEventListener("trace", (event) => {
      const trace = JSON.parse(event.data) as TraceEvent;
      setLiveTraces((current) => {
        if (current.some((item) => item.order === trace.order)) return current;
        return [...current, trace];
      });
    });

    stream.addEventListener("result", (event) => {
      const response = JSON.parse(event.data) as AssistantResponse;
      setResult(response);
      setLiveTraces(response.traces ?? []);
      setLoading(false);
      stream.close();
    });

    stream.addEventListener("error", (event) => {
      const messageEvent = event as MessageEvent;
      if (messageEvent.data) {
        try {
          const payload = JSON.parse(messageEvent.data) as { detail?: string };
          setError(payload.detail ?? "Assistant streaming failed.");
        } catch {
          setError("Assistant streaming failed.");
        }
      } else {
        setError("Assistant streaming connection failed.");
      }
      setLoading(false);
      stream.close();
    });
  }

  const summary = result?.report_summary ?? {};

  return (
    <div className="space-y-5">
      <div>
        <p className="text-sm font-semibold uppercase tracking-wide text-teal">Multi-Agent Operations</p>
        <h1 className="mt-1 text-3xl font-semibold">AI Assistant Dashboard</h1>
      </div>

      <section className="card p-4">
        <label className="text-sm font-medium text-slate-700" htmlFor="query">
          Prompt Input
        </label>
        <div className="mt-2 flex flex-col gap-3 md:flex-row">
          <textarea
            id="query"
            className="min-h-24 flex-1 rounded-md border border-line px-3 py-2 outline-none focus:border-teal focus:ring-2 focus:ring-teal/20"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
          />
          <button
            className="inline-flex items-center justify-center gap-2 rounded-md bg-teal px-4 py-2 font-medium text-white disabled:cursor-not-allowed disabled:opacity-60"
            onClick={submit}
            disabled={loading}
            title="Run assistant"
          >
            {loading ? <Loader2 className="h-4 w-4 animate-spin" aria-hidden /> : <SendHorizontal className="h-4 w-4" aria-hidden />}
            Run
          </button>
        </div>
        {error && <p className="mt-3 rounded-md bg-red-50 px-3 py-2 text-sm text-red-700">{error}</p>}
      </section>

      <div className="grid gap-4 md:grid-cols-3">
        <Metric label="Products" value={String(summary.product_count ?? "-")} />
        <Metric label="Low Stock" value={String(summary.low_stock_count ?? "-")} />
        <Metric label="Revenue Signal" value={summary.estimated_revenue ? `$${summary.estimated_revenue}` : "-"} />
      </div>

      <div className="grid gap-5 xl:grid-cols-[1.1fr_0.9fr]">
        <div className="space-y-5">
          <section className="card p-4">
            <h2 className="text-base font-semibold">Final AI Response</h2>
            <p className="mt-3 whitespace-pre-wrap text-sm leading-6 text-slate-700">
              {result?.final_response ?? "The final manager response will appear here."}
            </p>
          </section>
          <section className="card p-4">
            <h2 className="text-base font-semibold">Generated Recommendations</h2>
            <div className="mt-3 space-y-2">
              {(result?.recommendations ?? []).map((item) => (
                <p key={item} className="rounded-md border border-line bg-slate-50 px-3 py-2 text-sm text-slate-700">
                  {item}
                </p>
              ))}
              {!result?.recommendations?.length && <p className="text-sm text-slate-500">Recommendations will appear after execution.</p>}
            </div>
          </section>
          <section className="card p-4">
            <h2 className="text-base font-semibold">Report Summary</h2>
            <pre className="mt-3 overflow-auto rounded-md bg-slate-950 p-3 text-xs text-slate-100">
              {JSON.stringify(result?.report_summary ?? {}, null, 2)}
            </pre>
          </section>
        </div>
        <TracePanel traces={liveTraces} loading={loading} />
      </div>
    </div>
  );
}
