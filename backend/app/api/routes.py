import json
from typing import Any

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.agents.graph import run_retail_graph, stream_retail_graph
from app.db.database import database_status, list_products, update_product
from app.rag.documents import list_documents, save_uploaded_document
from app.rag.vector_store import build_vector_store, semantic_search, vector_store_status


router = APIRouter()


class AssistantRequest(BaseModel):
    query: str


class ProductUpdate(BaseModel):
    stock: int | None = None
    threshold: int | None = None


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


@router.get("/health")
async def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "database": database_status(),
        "vector_store": vector_store_status(),
    }


@router.post("/assistant")
async def assistant(request: AssistantRequest) -> dict[str, Any]:
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query is required.")
    try:
        return await run_retail_graph(request.query.strip())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/assistant/stream")
async def assistant_stream(query: str) -> StreamingResponse:
    if not query.strip():
        raise HTTPException(status_code=400, detail="Query is required.")

    async def events():
        try:
            async for payload in stream_retail_graph(query.strip()):
                yield f"event: {payload['type']}\n"
                yield f"data: {json.dumps(payload['data'])}\n\n"
        except Exception as exc:
            yield "event: error\n"
            yield f"data: {json.dumps({'detail': str(exc)})}\n\n"

    return StreamingResponse(events(), media_type="text/event-stream")


@router.get("/products")
async def products(search: str | None = None) -> list[dict[str, Any]]:
    return list_products(search)


@router.patch("/products/{product_id}")
async def patch_product(product_id: int, payload: ProductUpdate) -> dict[str, Any]:
    try:
        return update_product(product_id, stock=payload.stock, threshold=payload.threshold)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/documents")
async def documents() -> dict[str, Any]:
    return {"documents": list_documents(), "vector_store": vector_store_status()}


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)) -> dict[str, Any]:
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    path = save_uploaded_document(file.filename, content)
    status = build_vector_store()
    return {"uploaded": path.name, "vector_store": status}


@router.post("/documents/rebuild")
async def rebuild_documents() -> dict[str, Any]:
    try:
        return build_vector_store()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/documents/search")
async def search_documents(payload: SearchRequest) -> dict[str, Any]:
    try:
        return {"results": semantic_search(payload.query, payload.top_k)}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
