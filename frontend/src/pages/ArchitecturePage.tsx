import { ArrowDown, ArrowRight, BrainCircuit, Database, Mail, Network, SearchCode, Workflow } from "lucide-react";

const agents = [
  ["Manager Agent", "Interprets intent, coordinates LangGraph execution, and aggregates final recommendations."],
  ["Inventory Agent", "Checks stock, thresholds, and restocking signals through MCP inventory tools."],
  ["Customer Agent", "Searches feedback and complaints, then prepares notifications for urgent dissatisfaction."],
  ["Knowledge Agent", "Runs RAG retrieval, semantic search, and semantic ranking over FAISS."],
  ["Sales Agent", "Generates report summaries, revenue signals, and business insights."]
];

const stack = ["React", "TypeScript", "Tailwind CSS", "FastAPI", "LangGraph", "MCP Python SDK", "OpenAI", "FAISS", "SQLite"];

function NodeBox({ label, tone = "white" }: { label: string; tone?: "white" | "teal" | "amber" }) {
  const styles = {
    white: "border-line bg-white text-ink",
    teal: "border-teal bg-teal text-white",
    amber: "border-amber bg-amber text-white"
  };
  return <div className={`rounded-md border px-3 py-2 text-center text-sm font-medium shadow-soft ${styles[tone]}`}>{label}</div>;
}

export function ArchitecturePage() {
  return (
    <div className="space-y-5">
      <div>
        <p className="text-sm font-semibold uppercase tracking-wide text-teal">System Design</p>
        <h1 className="mt-1 text-3xl font-semibold">Architecture</h1>
      </div>

      <section className="card p-4">
        <h2 className="mb-4 text-base font-semibold">Interactive Architecture Diagram</h2>
        <div className="grid gap-4 xl:grid-cols-[1fr_auto_1fr]">
          <div className="space-y-3">
            <NodeBox label="User Prompt" />
            <div className="flex justify-center"><ArrowDown className="h-5 w-5 text-slate-400" aria-hidden /></div>
            <NodeBox label="LangGraph" tone="teal" />
            <div className="flex justify-center"><ArrowDown className="h-5 w-5 text-slate-400" aria-hidden /></div>
            <NodeBox label="Manager Agent" tone="teal" />
            <div className="grid gap-2 md:grid-cols-3">
              <NodeBox label="Inventory Agent" />
              <NodeBox label="Customer Agent" />
              <NodeBox label="Knowledge Agent" />
            </div>
            <NodeBox label="Sales Agent" />
          </div>
          <div className="hidden items-center xl:flex">
            <ArrowRight className="h-8 w-8 text-slate-400" aria-hidden />
          </div>
          <div className="space-y-3">
            <NodeBox label="MCP Client" tone="amber" />
            <div className="flex justify-center"><ArrowDown className="h-5 w-5 text-slate-400" aria-hidden /></div>
            <NodeBox label="MCP Protocol Communication" tone="amber" />
            <div className="flex justify-center"><ArrowDown className="h-5 w-5 text-slate-400" aria-hidden /></div>
            <NodeBox label="Retail MCP Server" tone="amber" />
            <div className="grid gap-2 md:grid-cols-2">
              <NodeBox label="get_inventory()" />
              <NodeBox label="update_inventory()" />
              <NodeBox label="search_documents()" />
              <NodeBox label="send_email()" />
              <NodeBox label="generate_report()" />
            </div>
            <div className="grid gap-2 md:grid-cols-4">
              <NodeBox label="SQLite" />
              <NodeBox label="FAISS RAG" />
              <NodeBox label="Email" />
              <NodeBox label="Reports" />
            </div>
          </div>
        </div>
      </section>

      <div className="grid gap-5 lg:grid-cols-3">
        <section className="card p-4">
          <div className="mb-3 flex items-center gap-2">
            <Workflow className="h-5 w-5 text-teal" aria-hidden />
            <h2 className="text-base font-semibold">LangGraph Workflow</h2>
          </div>
          <p className="text-sm leading-6 text-slate-600">
            A StateGraph maintains shared state across manager, inventory, customer, knowledge, sales, and final manager nodes. Each node appends trace events for execution order and timestamps.
          </p>
        </section>
        <section className="card p-4">
          <div className="mb-3 flex items-center gap-2">
            <Network className="h-5 w-5 text-teal" aria-hidden />
            <h2 className="text-base font-semibold">MCP Architecture</h2>
          </div>
          <p className="text-sm leading-6 text-slate-600">
            Agents use an MCP client to call a separate Retail MCP Server over protocol communication. The server owns SQLite, FAISS, notification preparation, and reporting tools.
          </p>
        </section>
        <section className="card p-4">
          <div className="mb-3 flex items-center gap-2">
            <SearchCode className="h-5 w-5 text-teal" aria-hidden />
            <h2 className="text-base font-semibold">RAG Pipeline</h2>
          </div>
          <p className="text-sm leading-6 text-slate-600">
            Documents are uploaded, text is extracted, chunks are embedded with OpenAI, vectors are normalized in FAISS, and search results are returned with semantic ranking scores.
          </p>
        </section>
      </div>

      <section className="card p-4">
        <h2 className="mb-3 text-base font-semibold">Agent Descriptions</h2>
        <div className="grid gap-3 md:grid-cols-2">
          {agents.map(([name, description]) => (
            <div key={name} className="rounded-md border border-line p-3">
              <div className="mb-1 flex items-center gap-2">
                <BrainCircuit className="h-4 w-4 text-teal" aria-hidden />
                <p className="font-medium">{name}</p>
              </div>
              <p className="text-sm leading-6 text-slate-600">{description}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="card p-4">
        <h2 className="mb-3 text-base font-semibold">Technology Stack</h2>
        <div className="flex flex-wrap gap-2">
          {stack.map((item) => (
            <span key={item} className="rounded-md border border-line bg-white px-3 py-2 text-sm font-medium">
              {item}
            </span>
          ))}
          <span className="inline-flex items-center gap-2 rounded-md border border-line bg-white px-3 py-2 text-sm font-medium">
            <Database className="h-4 w-4 text-teal" aria-hidden />
            SQLite Storage
          </span>
          <span className="inline-flex items-center gap-2 rounded-md border border-line bg-white px-3 py-2 text-sm font-medium">
            <Mail className="h-4 w-4 text-teal" aria-hidden />
            Nodemailer Ready
          </span>
        </div>
      </section>
    </div>
  );
}
