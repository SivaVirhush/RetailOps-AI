# Setup Guide for Recruiters / New Developers

## Getting Started

### 1. Clone and Install

```bash
git clone <your-repo-url>
cd ai-retail-intelligence-platform

# Backend
cd backend
python -m venv venv
# On Windows: venv\Scripts\activate
# On macOS/Linux: source venv/bin/activate
pip install -r requirements.txt

# Frontend (from project root)
cd frontend
npm install
```

### 2. Set Environment Variables

```bash
# In project root, create .env from .env.example
cp .env.example .env

# Edit .env and add:
# - OPENAI_API_KEY: Get from https://platform.openai.com/api-keys
# - EMAIL_USER & EMAIL_APP_PASSWORD: Optional, for email features
```

### 3. Run Locally

**Terminal 1 - Backend:**

```bash
cd backend
python run.py
# Backend runs on http://127.0.0.1:9001
```

**Terminal 2 - Frontend:**

```bash
cd frontend
npm run dev
# Frontend runs on http://127.0.0.1:5174
```

Open http://127.0.0.1:5174 in your browser.

## API Endpoints

### Health Check

- `GET /api/health` - System status and initialization

### Assistant (AI Agents)

- `POST /api/assistant` - Synchronous agent query
- `GET /api/assistant/stream?query=...` - Streaming agent responses

### Inventory

- `GET /api/products?search=...` - List products
- `PATCH /api/products/{id}` - Update stock/threshold

### Knowledge Base

- `GET /api/documents` - List documents
- `POST /api/documents/upload` - Upload new document
- `POST /api/documents/rebuild` - Rebuild vector store
- `POST /api/documents/search` - Semantic search

## Project Structure Reference

### Backend (`backend/`)

- **agents/** - LangGraph multi-agent orchestration and state management
- **api/** - FastAPI routes and SSE streaming
- **core/** - Environment configuration
- **db/** - SQLite inventory database
- **mcp/** - Model Context Protocol server and client
- **rag/** - Vector store, embeddings, and semantic search

### Frontend (`frontend/`)

- **components/** - React UI components (dashboard, trace panel, metrics)
- **pages/** - Application pages (assistant, inventory, knowledge base)
- **services/** - TypeScript API client with full type safety
- **types/** - Shared TypeScript interfaces

## Technology Stack

| Component         | Tech         | Version |
| ----------------- | ------------ | ------- |
| Backend Framework | FastAPI      | 0.115+  |
| Backend Async     | Uvicorn      | 0.34+   |
| AI Orchestration  | LangGraph    | 0.2+    |
| MCP Support       | MCP SDK      | 1.2+    |
| LLM               | OpenAI GPT   | 4o-mini |
| Vector DB         | FAISS        | 1.9+    |
| SQL DB            | SQLite       | 3.x     |
| Frontend          | React        | 18.3+   |
| Language          | TypeScript   | 5.7+    |
| Styling           | Tailwind CSS | 3.4+    |
| Build Tool        | Vite         | 6.0+    |

## Development Workflow

1. **Local Testing**

   ```bash
   npm run dev          # Frontend
   python run.py        # Backend (in another terminal)
   ```

2. **Code Quality**
   - Frontend: Uses TypeScript for type safety
   - Backend: Uses Pydantic for validation

3. **Git Workflow**
   - Create feature branch: `git checkout -b feature/your-feature`
   - Commit with conventional commits: `git commit -m "feat: description"`
   - Push and create Pull Request

## Troubleshooting

### "OPENAI_API_KEY is required"

- Ensure `.env` has `OPENAI_API_KEY=sk-...`
- Restart backend after updating `.env`

### Frontend can't connect to backend

- Check backend is running on port 9001
- Verify `VITE_API_BASE_URL` in frontend/.env

### Vector store not building

- Ensure FAISS is installed: `pip install faiss-cpu`
- Check document files exist in `backend/data/documents/`

## Next Steps

- See `DEPLOYMENT.md` for Vercel deployment
- See `GIT_WORKFLOW.md` for Git conventions
- Review `README.md` for architecture overview
