import { Clock3 } from "lucide-react";

import type { TraceEvent } from "../types/api";

type Props = {
  traces?: TraceEvent[];
  loading?: boolean;
};

export function TracePanel({ traces = [], loading = false }: Props) {
  return (
    <section className="card p-4">
      <div className="mb-3 flex items-center justify-between">
        <h2 className="text-base font-semibold">Agent Trace</h2>
        <span className="rounded-md bg-slate-100 px-2 py-1 text-xs text-slate-600">{traces.length} events</span>
      </div>
      <div className="space-y-3">
        {loading && (
          <div className="rounded-md border border-dashed border-teal/40 bg-teal/5 p-3 text-sm text-slate-600">
            Live execution in progress...
          </div>
        )}
        {!loading && traces.length === 0 && <p className="text-sm text-slate-500">Run a query to see execution logs.</p>}
        {traces.map((trace) => (
          <div
            key={`${trace.order}-${trace.timestamp}`}
            className="animate-[fadeIn_260ms_ease-out] flex gap-3 border-b border-line pb-3 transition-all duration-300 last:border-0 last:pb-0"
          >
            <div className="flex h-7 w-7 shrink-0 items-center justify-center rounded-md bg-teal text-xs font-semibold text-white">
              {trace.order}
            </div>
            <div className="min-w-0">
              <div className="flex flex-wrap items-center gap-2">
                <p className="font-medium">{trace.actor}</p>
                <span className="inline-flex items-center gap-1 text-xs text-slate-500">
                  <Clock3 className="h-3 w-3" aria-hidden />
                  {new Date(trace.timestamp).toLocaleTimeString()}
                </span>
              </div>
              <p className="text-sm text-slate-600">{trace.message}</p>
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
