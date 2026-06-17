from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import get_settings
from app.db.database import init_db
from app.rag.documents import ensure_sample_documents


app = FastAPI(
    title="AI Retail Intelligence Platform",
    description="Multi-agent retail operations prototype using LangGraph, MCP, RAG, FAISS, SQLite, and OpenAI.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.on_event("startup")
async def startup() -> None:
    init_db()
    ensure_sample_documents()


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "AI Retail Intelligence Platform backend is running."}
