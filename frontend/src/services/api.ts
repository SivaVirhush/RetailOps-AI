import type { AssistantResponse, DocumentRecord, Product, SearchResult, VectorStoreStatus } from "../types/api";

export const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:9001";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}/api${path}`, {
    headers: options?.body instanceof FormData ? undefined : { "Content-Type": "application/json" },
    ...options
  });
  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export const api = {
  askAssistant(query: string) {
    return request<AssistantResponse>("/assistant", {
      method: "POST",
      body: JSON.stringify({ query })
    });
  },
  products(search = "") {
    const suffix = search ? `?search=${encodeURIComponent(search)}` : "";
    return request<Product[]>(`/products${suffix}`);
  },
  updateProduct(id: number, payload: { stock?: number; threshold?: number }) {
    return request<Product>(`/products/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload)
    });
  },
  documents() {
    return request<{ documents: DocumentRecord[]; vector_store: VectorStoreStatus }>("/documents");
  },
  uploadDocument(file: File) {
    const form = new FormData();
    form.append("file", file);
    return request<{ uploaded: string; vector_store: VectorStoreStatus }>("/documents/upload", {
      method: "POST",
      body: form
    });
  },
  rebuildDocuments() {
    return request<VectorStoreStatus>("/documents/rebuild", { method: "POST" });
  },
  searchDocuments(query: string) {
    return request<{ results: SearchResult[] }>("/documents/search", {
      method: "POST",
      body: JSON.stringify({ query, top_k: 5 })
    });
  }
};
