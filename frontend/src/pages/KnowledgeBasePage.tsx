import { Database, FileUp, Loader2, RefreshCw, Search } from "lucide-react";
import { useEffect, useState } from "react";

import { Metric } from "../components/Metric";
import { api } from "../services/api";
import type { DocumentRecord, SearchResult, VectorStoreStatus } from "../types/api";

export function KnowledgeBasePage() {
  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [status, setStatus] = useState<VectorStoreStatus | null>(null);
  const [query, setQuery] = useState("Coffee Powder sales decline and customer complaints");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function load() {
    setError("");
    const response = await api.documents();
    setDocuments(response.documents);
    setStatus(response.vector_store);
  }

  async function upload(file: File | null) {
    if (!file) return;
    setLoading(true);
    setError("");
    try {
      await api.uploadDocument(file);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed.");
    } finally {
      setLoading(false);
    }
  }

  async function rebuild() {
    setLoading(true);
    setError("");
    try {
      setStatus(await api.rebuildDocuments());
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Vector rebuild failed.");
    } finally {
      setLoading(false);
    }
  }

  async function searchDocs() {
    setLoading(true);
    setError("");
    try {
      setResults((await api.searchDocuments(query)).results);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Semantic search failed.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load().catch((err) => setError(err instanceof Error ? err.message : "Unable to load documents."));
  }, []);

  return (
    <div className="space-y-5">
      <div>
        <p className="text-sm font-semibold uppercase tracking-wide text-teal">RAG and FAISS</p>
        <h1 className="mt-1 text-3xl font-semibold">Knowledge Base</h1>
      </div>

      {error && <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-700">{error}</p>}

      <div className="grid gap-4 md:grid-cols-3">
        <Metric label="Documents" value={status?.document_count ?? documents.length} />
        <Metric label="Vector Chunks" value={status?.chunk_count ?? 0} />
        <Metric label="Vector Store" value={status?.ready ? "Ready" : "Needs Build"} />
      </div>

      <section className="card p-4">
        <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
          <div>
            <h2 className="text-base font-semibold">Document Upload</h2>
            <p className="text-sm text-slate-500">Upload text files to chunk, embed, and store in FAISS immediately.</p>
          </div>
          <div className="flex gap-2">
            <label className="inline-flex cursor-pointer items-center gap-2 rounded-md border border-line bg-white px-3 py-2 text-sm font-medium">
              <FileUp className="h-4 w-4" aria-hidden />
              Upload
              <input className="hidden" type="file" accept=".txt,text/plain" onChange={(event) => void upload(event.target.files?.[0] ?? null)} />
            </label>
            <button className="inline-flex items-center gap-2 rounded-md bg-teal px-3 py-2 text-sm font-medium text-white" onClick={() => void rebuild()} title="Rebuild FAISS index">
              {loading ? <Loader2 className="h-4 w-4 animate-spin" aria-hidden /> : <RefreshCw className="h-4 w-4" aria-hidden />}
              Rebuild
            </button>
          </div>
        </div>
      </section>

      <div className="grid gap-5 xl:grid-cols-[0.85fr_1.15fr]">
        <section className="card p-4">
          <h2 className="mb-3 text-base font-semibold">Document List</h2>
          <div className="space-y-2">
            {documents.map((doc) => (
              <div key={doc.name} className="flex items-center justify-between rounded-md border border-line px-3 py-2">
                <div>
                  <p className="font-medium">{doc.category}</p>
                  <p className="text-xs text-slate-500">{doc.name}</p>
                </div>
                <Database className="h-4 w-4 text-teal" aria-hidden />
              </div>
            ))}
          </div>
        </section>
        <section className="card p-4">
          <h2 className="text-base font-semibold">Semantic Search and Ranking</h2>
          <div className="mt-3 flex flex-col gap-2 md:flex-row">
            <input
              className="h-10 flex-1 rounded-md border border-line px-3 outline-none focus:border-teal focus:ring-2 focus:ring-teal/20"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
            <button className="inline-flex items-center justify-center gap-2 rounded-md bg-teal px-3 py-2 font-medium text-white" onClick={() => void searchDocs()} title="Run semantic search">
              <Search className="h-4 w-4" aria-hidden />
              Search
            </button>
          </div>
          <div className="mt-4 space-y-3">
            {results.map((result) => (
              <div key={result.id} className="rounded-md border border-line p-3">
                <div className="flex items-center justify-between gap-3">
                  <p className="font-medium">{result.document}</p>
                  <span className="rounded-md bg-slate-100 px-2 py-1 text-xs">Rank {result.rank} | {result.score}</span>
                </div>
                <p className="mt-2 text-sm leading-6 text-slate-600">{result.text}</p>
              </div>
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}
