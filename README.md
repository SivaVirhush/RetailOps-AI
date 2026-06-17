# AI Retail Intelligence Platform

A production-grade **Agentic AI system** demonstrating multi-agent orchestration, MCP tool execution, RAG, semantic search, and real-time agent tracing. Built as a portfolio project showcasing advanced AI/ML engineering practices.

## Key Technical Achievements

- **LangGraph Multi-Agent Orchestration**: Manager, Inventory, Customer, Knowledge, and Sales agents with real state management and graph execution
- **Model Context Protocol (MCP)**: Real MCP client-server architecture using official MCP Python SDK
- **RAG Pipeline**: OpenAI embeddings, FAISS vector search, semantic ranking, and dynamic document ingestion
- **Real-Time Agent Tracing**: Live dashboard with Server-Sent Events streaming agent activity
- **SQLite Intelligence**: Inventory management with seeded retail data and threshold control
- **Full-Stack Implementation**: FastAPI backend + React/TypeScript frontend with Tailwind CSS

## Architecture Overview

```
User Query
   ↓
LangGraph Manager Agent
   ├─→ Inventory Agent
   ├─→ Customer Agent
   ├─→ Knowledge Agent
   └─→ Sales Agent
   ↓
MCP Client ↔ Retail MCP Server
   ├─→ Inventory Operations
   ├─→ Document Search
   ├─→ Email Notifications
   └─→ Report Generation
   ↓
SQLite / FAISS / OpenAI / Services
```

## What's Production-Ready

✅ LangGraph with real `StateGraph`, nodes, shared state, and async execution  
✅ MCP server and client with stdio protocol communication  
✅ Agents access tools through MCP (not direct function calls)  
✅ FAISS vector search with OpenAI embeddings  
✅ Live trace streaming via Server-Sent Events  
✅ CORS-enabled FastAPI with proper configuration  
✅ Type-safe React components with TypeScript  
✅ Environment variable management for deployment

## Quick Start

### Local Development

```bash
# Backend
cd backend
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
python run.py

# Frontend (another terminal)
cd frontend
npm install
npm run dev
```

### Environment Variables

Create `.env` in project root:

```env
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
EMAIL_USER=your_email
EMAIL_APP_PASSWORD=your_password
BACKEND_HOST=127.0.0.1
BACKEND_PORT=9001
FRONTEND_ORIGINS=http://localhost:5174
VITE_API_BASE_URL=http://127.0.0.1:9001
```

## Project Structure

```
ai-retail-intelligence-platform/
├── backend/
│   ├── app/
│   │   ├── agents/       LangGraph orchestration
│   │   ├── api/          FastAPI routes
│   │   ├── core/         Configuration
│   │   ├── db/           SQLite operations
│   │   ├── mcp/          MCP server & client
│   │   └── rag/          Vector search & embeddings
│   ├── data/             Documents & vector store
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   React UI components
│   │   ├── pages/        Page layouts
│   │   ├── services/     API client
│   │   └── types/        TypeScript types
│   └── package.json
└── README.md
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for step-by-step Vercel deployment guide.

### Technologies

- **Backend**: FastAPI, LangGraph, MCP SDK, FAISS, OpenAI
- **Frontend**: React 18, TypeScript, Tailwind CSS, Vite
- **Infrastructure**: SQLite, FAISS, Vercel

## Security

- API credentials managed via environment variables
- `.env` excluded from git via `.gitignore`
- CORS properly configured
- No hardcoded secrets in source code

## Local Setup

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Backend URL:

```text
http://127.0.0.1:9001
```

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://127.0.0.1:5174
```

## Key API Endpoints

- `GET /api/health`
- `POST /api/assistant`
- `GET /api/assistant/stream`
- `GET /api/products`
- `PATCH /api/products/{product_id}`
- `GET /api/documents`
- `POST /api/documents/upload`
- `POST /api/documents/rebuild`
- `POST /api/documents/search`

## Vercel Deployment Notes

This repository is prepared for **Vercel frontend deployment**.

The included `vercel.json` builds the React frontend from the `frontend` directory and rewrites all routes to `index.html` for React Router support.

On Vercel, set:

```text
VITE_API_BASE_URL=https://your-backend-api-url
```

The FastAPI backend should be deployed separately on a Python-friendly host such as Render, Railway, Fly.io, or an AWS instance. This is recommended because the backend uses:

- Long-running FastAPI routes
- Server-Sent Events for live traces
- MCP stdio subprocess communication
- Local SQLite and FAISS runtime files

For backend deployment, set:

```text
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4o-mini
FRONTEND_ORIGINS=https://your-vercel-app.vercel.app
```

## Git Safety

Ignored from git:

- `.env` and all secret files
- Python virtual environments
- `node_modules`
- frontend build output
- local logs
- generated SQLite database
- generated FAISS vector store

Tracked intentionally:

- Source code
- Requirements/package manifests
- Sample retail documents
- `.env.example`
- Vercel config
- README

## Verification

```powershell
cd frontend
npm run build
```

```powershell
cd backend
.\.venv\Scripts\python.exe -m compileall app
```

MCP smoke test:

```powershell
.\.venv\Scripts\python.exe -c "exec('import asyncio\nfrom app.mcp.client import RetailMCPClient\nasync def main():\n    data = await RetailMCPClient().call_tool(\'get_inventory\', {\'search\': \'Coffee\'})\n    print(data[\'count\'])\nasyncio.run(main())')"
```

Expected output:

```text
1
```

## Portfolio Summary

Built a full-stack Agentic AI retail intelligence platform with LangGraph multi-agent orchestration, MCP client-server tool execution, OpenAI-powered RAG, FAISS semantic search, SQLite inventory analytics, dynamic document ingestion, and real-time agent trace visualization.
