export type Product = {
  id: number;
  product_name: string;
  stock: number;
  price: number;
  threshold: number;
  units_sold: number;
};

export type TraceEvent = {
  order: number;
  timestamp: string;
  actor: string;
  message: string;
};

export type AssistantResponse = {
  query: string;
  intent?: string;
  final_response?: string;
  recommendations?: string[];
  report_summary?: Record<string, unknown>;
  traces?: TraceEvent[];
  knowledge?: {
    results?: SearchResult[];
  };
};

export type SearchResult = {
  id: string;
  document: string;
  category: string;
  text: string;
  score: number;
  rank: number;
};

export type DocumentRecord = {
  name: string;
  category: string;
  size: number;
};

export type VectorStoreStatus = {
  ready: boolean;
  document_count: number;
  chunk_count: number;
  embedding_model: string;
  index_path: string;
};
