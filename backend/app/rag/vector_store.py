import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import faiss
import numpy as np
from openai import OpenAI

from app.core.config import DOCUMENTS_DIR, VECTOR_DIR, get_settings
from app.rag.documents import ensure_sample_documents, list_documents


INDEX_PATH = VECTOR_DIR / "retail.faiss"
METADATA_PATH = VECTOR_DIR / "metadata.json"
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSION = 1536


@dataclass
class Chunk:
    id: str
    document: str
    category: str
    text: str


def chunk_text(text: str, max_chars: int = 700, overlap: int = 120) -> list[str]:
    normalized = " ".join(text.split())
    if not normalized:
        return []
    chunks: list[str] = []
    start = 0
    while start < len(normalized):
        end = min(start + max_chars, len(normalized))
        chunks.append(normalized[start:end])
        if end == len(normalized):
            break
        start = max(0, end - overlap)
    return chunks


def load_chunks() -> list[Chunk]:
    ensure_sample_documents()
    chunks: list[Chunk] = []
    for doc_path in sorted(DOCUMENTS_DIR.glob("*.txt")):
        category = doc_path.stem.replace("_", " ").title()
        text = doc_path.read_text(encoding="utf-8", errors="ignore")
        for index, chunk in enumerate(chunk_text(text)):
            chunks.append(
                Chunk(
                    id=f"{doc_path.name}:{index}",
                    document=doc_path.name,
                    category=category,
                    text=chunk,
                )
            )
    return chunks


def _client() -> OpenAI:
    settings = get_settings()
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required for embeddings and RAG search.")
    return OpenAI(api_key=settings.openai_api_key)


def embed_texts(texts: list[str]) -> np.ndarray:
    if not texts:
        return np.empty((0, EMBEDDING_DIMENSION), dtype="float32")
    response = _client().embeddings.create(model=EMBEDDING_MODEL, input=texts)
    vectors = np.array([item.embedding for item in response.data], dtype="float32")
    faiss.normalize_L2(vectors)
    return vectors


def build_vector_store() -> dict[str, Any]:
    VECTOR_DIR.mkdir(parents=True, exist_ok=True)
    chunks = load_chunks()
    vectors = embed_texts([chunk.text for chunk in chunks])
    index = faiss.IndexFlatIP(EMBEDDING_DIMENSION)
    index.add(vectors)
    faiss.write_index(index, str(INDEX_PATH))
    METADATA_PATH.write_text(
        json.dumps([chunk.__dict__ for chunk in chunks], indent=2),
        encoding="utf-8",
    )
    return vector_store_status()


def ensure_vector_store() -> None:
    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        build_vector_store()


def semantic_search(query: str, top_k: int = 5) -> list[dict[str, Any]]:
    ensure_vector_store()
    index = faiss.read_index(str(INDEX_PATH))
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    query_vector = embed_texts([query])
    scores, indices = index.search(query_vector, min(top_k, len(metadata)))
    results: list[dict[str, Any]] = []
    for rank, (score, idx) in enumerate(zip(scores[0], indices[0]), start=1):
        if idx < 0:
            continue
        item = dict(metadata[int(idx)])
        item["score"] = round(float(score), 4)
        item["rank"] = rank
        results.append(item)
    return results


def vector_store_status() -> dict[str, Any]:
    doc_count = len(list_documents())
    chunk_count = 0
    if METADATA_PATH.exists():
        chunk_count = len(json.loads(METADATA_PATH.read_text(encoding="utf-8")))
    return {
        "index_path": str(INDEX_PATH),
        "metadata_path": str(METADATA_PATH),
        "ready": INDEX_PATH.exists() and METADATA_PATH.exists(),
        "document_count": doc_count,
        "chunk_count": chunk_count,
        "embedding_model": EMBEDDING_MODEL,
    }


def rag_context(query: str, top_k: int = 5) -> dict[str, Any]:
    results = semantic_search(query, top_k=top_k)
    context = "\n\n".join(
        f"[{item['rank']}] {item['document']} ({item['category']}, score={item['score']}): {item['text']}"
        for item in results
    )
    return {"query": query, "context": context, "results": results}
