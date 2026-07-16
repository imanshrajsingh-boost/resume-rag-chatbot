# 🤖 Resume RAG Chatbot
**Live Website** : https://resume-rag-chatbot-of-ansh.streamlit.app/
A Retrieval-Augmented Generation (RAG) chatbot that answers questions about a candidate's resume — built from scratch to understand every layer of a modern agentic RAG system: chunking, embeddings, vector search, LLM orchestration with LangGraph, semantic caching, and LLM-based guardrails.

Ask it things like *"What ML projects has this candidate worked on?"* or *"What's their tech stack?"* and it answers strictly from the resume content — no hallucinated details, and unsafe or off-topic questions are filtered before they ever reach the LLM.

## ✨ Features

- **PDF ingestion pipeline** — extracts and chunks resume text with configurable overlap
- **Semantic retrieval** — Gemini embeddings + ChromaDB (persistent, disk-backed) vector search
- **LangGraph orchestration** — a two-node graph (`retriever → responder`) drives the RAG flow
- **Semantic caching** — repeated or similarly-worded questions are answered from cache instead of hitting the LLM again, cutting latency and token cost
- **LLM-based guardrails** — a single classification call flags queries as `HARMFUL`, `UNRELATED`, or `SAFE` before generation, with their own caches
- **Multi-model fallback** — automatically retries with a backup Groq model if the primary one fails
- **Layered error handling** — inner functions raise descriptive exceptions; the outer entry point catches everything and returns a clean, user-facing message instead of crashing
- **FastAPI + Streamlit** — a REST endpoint (`/ask`) and a chat UI, both calling the same core logic

## 🏗️ Architecture

```
PDF → extract & chunk → embed (Gemini) → store (ChromaDB)
                                              │
User query ──► Guardrail classify ──► Cache check ──► LangGraph (retrieve → respond) ──► Answer
                     │                                              │
              guardrail_cache                                answer_cache
```

## 📁 Project Structure

```
resume-rag-chatbot/
├── config.py          # Loads API keys from .env
├── chunking.py         # TextChunker — splits text with overlap
├── embeddings.py        # Gemini embedding wrapper
├── vectorstore.py        # Persistent ChromaDB client + collection
├── cache.py               # Semantic cache lookup (cosine similarity)
├── guardrails.py           # LLM-based query classification
├── llm.py                   # Groq client + multi-model fallback
├── graph.py                  # RAGState + LangGraph nodes and graph
├── ingest.py                  # One-time script: PDF → chunks → embeddings → ChromaDB
├── main.py                     # get_safe_answer() + FastAPI /ask endpoint
├── streamlit_app.py             # Chat UI
└── requirements.txt
```

## 🚀 Getting Started

### 1. Clone and set up a virtual environment
```bash
git clone https://github.com/imanshrajsingh-boost/resume-rag-chatbot.git
cd resume-rag-chatbot
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

### 2. Add your API keys
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key
```

### 3. Ingest a resume
Place a PDF in the project folder and update the path in `ingest.py`, then run:
```bash
python ingest.py
```
This extracts, chunks, embeds, and stores the resume in a local persistent ChromaDB (`chroma_db/`).

### 4. Run it

**As an API:**
```bash
uvicorn main:fastapi_app --reload
```
Then `POST` to `http://127.0.0.1:8000/ask`:
```json
{ "query": "What ML projects has this candidate done?" }
```

**As a chat UI:**
```bash
streamlit run streamlit_app.py
```

## 🧠 Design Notes

- **Persistent vs. in-memory storage**: ChromaDB and the caches are process-local. `PersistentClient` is used for the vector store so ingested data survives across runs; the in-memory caches reset on restart by design (a straightforward next step is persisting them too, e.g. to disk or Redis).
- **Guardrails as a single classification call**: rather than separate harmful/relevance checks (two LLM calls), one prompt classifies into `HARMFUL` / `UNRELATED` / `SAFE`, keeping the extra safety check cost-neutral.
- **Error handling pattern**: helper functions (`get_embedding`, the graph nodes) `raise` with context; only the outermost function (`get_safe_answer`) catches everything and returns a safe fallback message — so failures are visible during development but invisible to the end user.

## 🛣️ Roadmap

- [ ] Persist caches to disk instead of in-memory dicts
- [ ] Cache invalidation when the source resume changes
- [ ] Swap keyword-only guardrail cache for stricter safety coverage
- [ ] Basic RAG evaluation (retrieval accuracy, groundedness)

## 🛠️ Tech Stack

Python · LangGraph · ChromaDB · Google Gemini (embeddings) · Groq (Llama 3.3 / 3.1) · FastAPI · Streamlit
