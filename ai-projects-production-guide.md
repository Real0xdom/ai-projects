# Production-Grade AI Projects: Build Guide for Job-Ready Portfolio
**For: Pranav | Advaita AI Systems | Target: 10–20 LPA AI Automation Engineer roles**

---

## The Philosophy Before the Code

You're not building toys. Every project here should answer "yes" to three questions when a hiring manager looks at it:

1. Does it solve a real problem for a real user?
2. Would I trust this in production without babysitting it?
3. Can I see the engineer's thinking in the architecture, not just the code?

That means: FastAPI, not Jupyter notebooks. Docker, not "it works on my machine." LangSmith traces and Ragas evals, not just a demo video. Supabase + GitHub Actions, not localhost.

**One rule across all 7 projects: build the smallest possible thing, but build it right.**

---

## Industry Demand Reality Check (May 2026)

| Project | Market Signal | India Demand |
|---|---|---|
| RAG + Evals | 13.6% of AI engineer JDs | Highest priority |
| Multi-Agent (LangGraph) | 300% LinkedIn growth YoY | Fastest growing |
| MCP Server | Explicitly in Indian JDs now | Early mover edge |
| Fine-Tuned Model | LLMOps = top bridge skill | Strong differentiator |
| Voice AI | Niche but growing | CA student market is real |
| Offline App | Enterprise differentiator | Lower urgency |
| PDF AI Chatbot | Every company wants this | Universal entry-level proof |

**Build order: 1 → 2 → 3 → 4 → 5 → 6 → 7**

---

## Common Infrastructure (Set This Up ONCE, Week 1)

Before touching any individual project, set up the shared backbone. All 6 projects will live on this.

### Repository Structure
```
ai-portfolio/
├── infrastructure/
│   ├── docker-compose.yml       # Runs all projects locally
│   ├── .github/workflows/       # CI/CD per project
│   └── supabase/migrations/     # All DB schemas
├── 01-rag-evals/
├── 02-mcp-server/
├── 03-multi-agent/
├── 04-fine-tuned-model/
├── 05-voice-ai/
├── 06-offline-app/
└── 07-pdf-chatbot/
```

### Shared Stack (Set Up Once)

**Supabase** — One project, multiple schemas (one per portfolio project). Free tier handles all 6.

**LangSmith** — Free tier. Every LLM call in every project gets traced here automatically. This alone impresses interviewers.

**GitHub Actions** — One workflow per project: lint → test → build Docker image → push to registry → deploy.

**Render or Railway** — Free/cheap hosting. Each project gets its own service.

**Docker Hub or GHCR** — Store your built images. Shows you think in containers.

### Shared Python Project Setup (copy this into each project)
```
project/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py        # Pydantic settings from env vars
│   │   └── logger.py        # Structured logging (structlog)
│   ├── services/            # Business logic, LLM calls
│   └── models/              # Pydantic request/response models
├── tests/
│   ├── unit/
│   └── integration/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml           # Or requirements.txt
├── .env.example
└── README.md                # Architecture diagram + how to run
```

**Non-negotiable in every project:**
- `pyproject.toml` with `ruff` for linting
- Pydantic settings class reading from env vars (no hardcoded secrets)
- Structured logging with `structlog` or Python's `logging`
- At least 3 unit tests and 1 integration test
- `Dockerfile` with multi-stage build (builder + runtime stage)
- `README.md` with architecture diagram (even ASCII art counts)

---

## Project 1: RAG Pipeline + Evals
**Build Time: 8–10 days | Industry Demand: HIGHEST | Build This First**

### The One Use Case
A law firm's junior associate can ask natural language questions across hundreds of past case judgments, contracts, and legal briefs — and get answers grounded in actual documents with the source section cited, plus a faithfulness score on every response.

**Industries this applies to:** Legal, Healthcare (clinical guidelines), EdTech (course content Q&A), HR (policy handbook search), BFSI (regulatory circulars) — the architecture is identical, only the documents change.

**What you demonstrate:** You don't just build RAG. You measure whether it actually works. That evals mindset is what separates you from 90% of candidates.

---

### Architecture

```
[PDF Documents]
      │
      ▼
[Document Loader]  ←── LangChain PyPDFLoader
      │
      ▼
[Text Chunker]     ←── RecursiveCharacterTextSplitter (chunk=800, overlap=100)
      │
      ▼
[Embedder]         ←── sentence-transformers/all-MiniLM-L6-v2 (free, local)
      │
      ▼
[pgvector]         ←── Supabase (documents table with vector column)
      │
[Query Time]
      │
[User Query] → [Embed Query] → [Similarity Search top-5]
                                        │
                               [Context Assembly]
                                        │
                               [Claude API + System Prompt]
                                        │
                               [Response + Source Chunks]
                                        │
                               [LangSmith Trace]
                                        │
                               [Ragas Eval Score]
```

### Tech Stack
- **FastAPI** — API layer (2 endpoints: `/ingest` and `/query`)
- **LangChain** — Document loading, chunking, retrieval chain
- **Supabase pgvector** — Vector store (no separate Pinecone account needed)
- **sentence-transformers** — Local embedding (free, no API cost)
- **Claude API (claude-haiku-4-5)** — Generation (cheap for dev)
- **LangSmith** — Tracing every chain run
- **Ragas** — Automated evaluation (faithfulness, answer relevance, context precision)
- **Streamlit** — Simple frontend (faster than React for this project)
- **Docker** — Containerized deployment
- **Render** — Free hosting

### What to Actually Build (Minimal, Production-Ready)

**Ingestion pipeline (`/ingest` endpoint):**
- Accept PDF upload
- Chunk it with overlap
- Embed each chunk
- Store in Supabase with metadata (doc_name, chunk_index, created_at)
- Return number of chunks stored

**Query pipeline (`/query` endpoint):**
- Accept question string
- Embed it
- Retrieve top-5 similar chunks from pgvector
- Build prompt: system prompt + retrieved context + question
- Call Claude API
- Log full trace to LangSmith
- Return: answer + source chunks + confidence note

**Eval script (run separately, not in API):**
- Prepare 10-20 question/ground-truth answer pairs (about your legal documents — e.g., "What is the limitation period for filing a civil suit?" answered from the Limitation Act PDF you ingested)
- Run each question through your RAG pipeline
- Score with Ragas: faithfulness, answer_relevance, context_precision
- Output a markdown table with scores
- This becomes your README's "Evaluation Results" section

**Supabase Schema:**
```sql
-- Enable pgvector extension
create extension vector;

create table documents (
  id uuid primary key default gen_random_uuid(),
  content text not null,
  embedding vector(384),       -- all-MiniLM-L6-v2 is 384 dims
  metadata jsonb default '{}',
  created_at timestamptz default now()
);

create index on documents using ivfflat (embedding vector_cosine_ops);
```

### Production Touches
- Rate limiting on the `/query` endpoint (slowapi)
- Request/response logging to Supabase (query, response, latency, ragas score)
- Health check endpoint `/health`
- Docker multi-stage build (keep image under 500MB)
- GitHub Actions: on push to main → build image → deploy to Render

### What This Proves on Resume
"Built a RAG pipeline for legal document search with automated Ragas evals, achieving X faithfulness score on case law Q&A. Deployed on Render with LangSmith observability and pgvector retrieval. Architecture applies to any document-heavy domain."

---

## Project 2: MCP Server
**Build Time: 5–7 days | Industry Demand: EARLY MOVER | Build Second**

### The One Use Case
An operations manager at a D2C e-commerce brand can ask Claude "How many orders are stuck in transit for more than 5 days?" or "Show me return rate by SKU this week" — and Claude calls your MCP server to query the order management database and return a live answer, zero dashboard-clicking required.

**Industries this applies to:** E-commerce ops, SaaS product analytics, DevOps (query deployment status + incident tickets), HR (query headcount and leave data) — same MCP pattern, different DB schema.

**What you demonstrate:** You understand the emerging agentic infrastructure layer. MCP is showing up in Indian JDs right now. Most candidates have never built one.

---

### Architecture

```
[Claude Desktop / Claude API]
        │
        │  MCP Protocol (JSON-RPC over stdio/SSE)
        ▼
[Your MCP Server]  ←── Python + FastMCP library
        │
        ├── tool: get_orders(status, date_range, sku?)
        ├── tool: get_return_rate(sku, period)
        ├── tool: get_inventory_levels(warehouse?)
        ├── tool: get_stuck_shipments(days_threshold)
        └── resource: schema://orderdb  (exposes DB schema as context)
        │
        ▼
[Supabase PostgreSQL]
        │
        ├── orders table
        ├── shipments table
        ├── inventory table
        └── returns table
```

### Tech Stack
- **FastMCP** (Python library) — Makes building MCP servers trivial
- **Supabase Python client** — DB access from the server
- **Pydantic** — Tool input/output validation
- **uvicorn** — Serve over HTTP/SSE for remote access
- **Docker** — Deploy as a standalone service
- **Claude Desktop** — Test locally; Claude API — integrate programmatically

### What to Actually Build

**4 MCP Tools:**

```python
# tools/orders.py

@mcp.tool()
async def get_orders(
    status: str,           # "pending" | "shipped" | "delivered" | "returned"
    start_date: str,
    end_date: str,
    sku: str | None = None
) -> list[dict]:
    """
    Retrieves orders filtered by status and date range.
    Optionally filter by SKU to see performance of a specific product.
    """
    # query Supabase orders table, return list
    ...

@mcp.tool()
async def get_stuck_shipments(days_threshold: int = 5) -> list[dict]:
    """
    Returns all shipments that have been in transit for more than
    days_threshold days without a delivery scan. Include courier name,
    tracking ID, and last known location.
    """
    ...

@mcp.tool()
async def get_return_rate(sku: str, period: str = "last_30_days") -> dict:
    """
    Returns the return rate, top return reasons, and refund amount
    for a given SKU over the specified period.
    """
    ...

@mcp.tool()
async def get_inventory_levels(warehouse: str | None = None) -> list[dict]:
    """
    Returns current stock levels by SKU. If warehouse is specified,
    filters to that location. Flags SKUs below reorder threshold.
    """
    ...
```

**1 MCP Resource:**
```python
@mcp.resource("schema://orderdb")
async def get_schema() -> str:
    """Expose the order DB schema so Claude understands the data model."""
    return SCHEMA_DESCRIPTION  # plain text describing tables and columns
```

**Test It Two Ways:**
1. Connect to Claude Desktop via `claude_desktop_config.json` — demo that Claude can answer "Which SKUs have a return rate above 15% this month?" using your tools
2. Write a Python script that calls Claude API with MCP tool definitions — shows you can integrate programmatically

### Production Touches
- Auth: API key header validation on every tool call
- Input validation: Pydantic models for all tool inputs
- Error handling: Return structured errors, not stack traces
- Rate limiting per api_key
- All tool calls logged to Supabase (tool_name, input, output, latency)

### What This Proves on Resume
"Built and deployed a custom MCP server exposing e-commerce order data as Claude-callable tools. Enables ops teams to query live order status, return rates, and inventory levels in natural language — zero dashboard switching. Pattern applicable to any business data layer."

---

## Project 3: Multi-Agent System (LangGraph)
**Build Time: 10–14 days | Industry Demand: FASTEST GROWING | Build Third**

### The One Use Case
An insurance operations team enters a claim ID. Three agents — Planner, Researcher, and Writer — automatically investigate the claim: pulling policy details, checking historical fraud signals, cross-referencing submitted documents, and producing a structured assessment report for a human adjuster to review and approve.

**Industries this applies to:** Insurance (claim assessment), Real estate (due diligence reports), Marketing agencies (automated campaign briefs), Recruiting (candidate shortlist reports) — same LangGraph pattern, different tools and data sources.

**What you demonstrate:** You understand stateful agent orchestration, error recovery, and human-in-the-loop patterns — exactly what "agentic AI engineer" job listings ask for.

---

### Architecture

```
[User Input: claim_id]
        │
        ▼
[Planner Agent]  ←── Claude (decides which sub-tasks to run)
        │
        ├── Task 1: Fetch policy and coverage details
        ├── Task 2: Pull claim documents submitted by claimant
        ├── Task 3: Check historical fraud signals for this customer
        └── Task 4: Cross-reference incident date with policy active period
        │
        ▼  (LangGraph State passes between nodes)
[Researcher Agent]  ←── Calls MCP tools + internal DB queries
        │
        ├── get_policy(claim_id)
        ├── get_claim_documents(claim_id)
        ├── get_fraud_signals(customer_id)
        └── Returns: structured research_results dict
        │
        ▼
[Writer Agent]  ←── Claude formats final report
        │
        └── Produces: Structured claim assessment (approve / investigate / reject recommendation)
        │
        ▼
[Human Review Gate]  ←── LangGraph interrupt_before node
        │   (Adjuster reviews and approves before report is filed)
        ▼
[Report Stored in Supabase + returned to adjuster UI]
```

### Tech Stack
- **LangGraph** — Agent state machine (NOT LangChain LCEL — LangGraph is the right tool here)
- **Claude API** — Each agent uses claude-sonnet-4-6 (Planner/Writer) or haiku-4-5 (Researcher)
- **FastAPI** — Trigger the graph via HTTP, stream progress via SSE
- **Supabase** — State checkpointing (LangGraph has a built-in Postgres checkpointer)
- **LangSmith** — Full multi-agent trace visualization
- **React (simple)** — Shows real-time agent progress and final report
- **Docker + Render** — Deployment

### What to Actually Build

**LangGraph State:**
```python
from typing import TypedDict, Annotated
from langgraph.graph import add_messages

class ClaimInvestigationState(TypedDict):
    claim_id: str
    tasks: list[str]              # Planner output
    research_results: dict        # Researcher output
    report_draft: str             # Writer output
    human_approved: bool
    final_report: str
    recommendation: str           # "approve" | "investigate" | "reject"
    messages: Annotated[list, add_messages]
```

**Graph Nodes:**
```python
def planner_node(state): ...    # Decides task list
def researcher_node(state): ... # Executes tasks via MCP + RAG
def writer_node(state): ...     # Drafts report from research
def human_review_node(state): ... # LangGraph interrupt point
def finalizer_node(state): ...  # Stores and returns final report
```

**Graph Edges:**
- planner → researcher → writer → human_review → finalizer
- Add conditional edge: if researcher hits an error, loop back to planner with error context (this is the error recovery pattern interviewers ask about)

**Streaming API:**
```python
@router.post("/claim-assessment/stream")
async def stream_assessment(request: ClaimRequest):
    async def generate():
        async for chunk in graph.astream(initial_state):
            yield f"data: {json.dumps(chunk)}\n\n"
    return StreamingResponse(generate(), media_type="text/event-stream")
```

### Production Touches
- LangGraph Postgres checkpointing (resume interrupted runs)
- Each node has retry logic with exponential backoff
- Human-in-the-loop interrupt (adjuster must approve before report is filed)
- LangSmith trace shows full multi-agent call graph — screenshot this for your portfolio
- Timeout handling per node (researcher gets 30s max)

### What This Proves on Resume
"Built a 3-agent LangGraph system for insurance claim investigation. Planner decomposes the claim into research tasks, Researcher gathers policy and fraud signal data, Writer produces structured assessment with recommendation. Includes human-in-the-loop adjuster review gate and Postgres-backed state checkpointing."

---

## Project 4: Fine-Tuned Model (LoRA/QLoRA)
**Build Time: 7–10 days | Industry Demand: HIGH (LLMOps bridge skill) | Build Fourth**

### The One Use Case
Fine-tune Llama 3 8B to automatically classify e-commerce product listing descriptions into the correct category and subcategory tree — better than base Llama 3 and on par with Claude Haiku — at 10x lower inference cost per SKU.

**Industries this applies to:** E-commerce (product categorization), Healthcare (ICD medical coding), Customer support (ticket routing), Legal (document classification) — same fine-tuning methodology, different dataset.

**What you demonstrate:** You understand the full model lifecycle: dataset curation → fine-tuning → evaluation → deployment. The benchmark comparison is the key artifact.

---

### Architecture

```
[Phase 1: Dataset]
Product Listing Descriptions  →  Category / Subcategory
"Slim fit stretch denim jeans for men, 32 waist"  →  "Clothing > Men > Jeans"
"Stainless steel insulated water bottle 1L BPA free"  →  "Kitchen > Drinkware > Bottles"
"Sony WH-1000XM5 wireless noise cancelling headphones"  →  "Electronics > Audio > Headphones"
(600–900 pairs — source from open datasets like Amazon ESCI or manually label)

[Phase 2: Fine-Tuning]
Base: meta-llama/Meta-Llama-3-8B-Instruct
Method: QLoRA (4-bit quantization + LoRA adapters)
Tool: Unsloth (2x faster than HuggingFace on Colab T4)
Platform: Google Colab (free T4) or Kaggle (free P100)
Epochs: 3, LoRA rank: 16, alpha: 32

[Phase 3: Evaluation]
Test set: 100 held-out pairs
Metrics: Exact match %, Top-3 accuracy %, Latency (ms)
Compare:
  - Base Llama 3 8B
  - Your fine-tuned Llama 3 8B
  - Claude Haiku (API)
  - Keyword/rule-based baseline

[Phase 4: Serving]
Option A (local): Ollama with GGUF export
Option B (cloud): HuggingFace Inference Endpoints (free tier)
Wrap with FastAPI → drop-in replacement for any Claude API call doing classification
```

### Tech Stack
- **Unsloth** — Fine-tuning (use this over vanilla HuggingFace Trainer — 2x faster, less VRAM)
- **HuggingFace Transformers + PEFT** — Model loading and LoRA
- **bitsandbytes** — 4-bit quantization
- **Google Colab** — Free T4 GPU for training
- **Ollama** — Local serving of the fine-tuned GGUF model
- **FastAPI** — Wrap the local model with the same API interface as your Claude calls
- **Weights & Biases (W&B)** — Log training loss curves (free tier)

### What to Actually Build

**Dataset Format (JSONL):**
```jsonl
{"instruction": "Classify this product listing into the correct category tree", "input": "Slim fit stretch denim jeans for men, 32 waist, dark wash", "output": "Clothing > Men > Bottoms > Jeans"}
{"instruction": "Classify this product listing into the correct category tree", "input": "Stainless steel insulated water bottle 1L BPA free leak proof", "output": "Kitchen & Dining > Drinkware > Water Bottles"}
{"instruction": "Classify this product listing into the correct category tree", "input": "Sony WH-1000XM5 wireless noise cancelling over-ear headphones", "output": "Electronics > Audio > Headphones > Over-Ear"}
```

**Training Script (Colab):**
```python
from unsloth import FastLanguageModel
# Load with 4-bit quantization
model, tokenizer = FastLanguageModel.from_pretrained(
    "unsloth/llama-3-8b-Instruct-bnb-4bit",
    max_seq_length=512,
    load_in_4bit=True,
)
# Apply LoRA
model = FastLanguageModel.get_peft_model(
    model, r=16, lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
)
# Train with SFTTrainer
# ... (standard HuggingFace Trainer setup)
# Export to GGUF for Ollama
model.save_pretrained_gguf("product-classifier", tokenizer, quantization_method="q4_k_m")
```

**Benchmark Script:**
```python
# benchmark.py — The artifact that proves the work
# Test 100 held-out product listing / category pairs
# Score each model
# Output: benchmark_results.json + benchmark_results.md table
```

**The benchmark table (put this in your README):**
| Model | Exact Match | Top-3 Acc | Avg Latency | Cost/1000 calls |
|---|---|---|---|---|
| Rule-Based Keyword Match | 54% | 68% | 3ms | ₹0 |
| Base Llama 3 8B | 51% | 67% | 340ms | ₹0 (local) |
| **Fine-tuned Llama 3 8B** | **84%** | **93%** | 340ms | ₹0 (local) |
| Claude Haiku | 81% | 90% | 890ms | ₹0.18 |

*(Numbers will vary — what matters is you ran the actual comparison)*

### Production Touches
- Model versioned in HuggingFace Hub (private repo is fine)
- W&B run with loss curves linked in README
- FastAPI wrapper with the same request/response schema as your Claude API calls (drop-in replacement)
- Docker image with Ollama + your model pre-pulled

### What This Proves on Resume
"Fine-tuned Llama 3 8B using QLoRA on 800 e-commerce product listing examples for category classification. Fine-tuned model outperforms base Llama by 33% on exact match and matches Claude Haiku at zero inference cost. Benchmarked with W&B experiment tracking. Methodology directly applicable to any text classification task."

---

## Project 5: Voice AI Study Coach
**Build Time: 7–10 days | Industry Demand: GROWING | Build Fifth**

### The One Use Case
Before a doctor's appointment, a patient calls in and speaks with an AI voice assistant that collects their symptoms, medical history, current medications, and reason for visit — producing a structured intake summary for the doctor to review before they walk into the room.

**Industries this applies to:** Healthcare (patient intake), Customer support (tier-1 triage before human agent), Real estate (property inquiry qualification), EdTech (spoken quiz and feedback) — same STT → LLM → TTS pipeline, different system prompt and output schema.

**What you demonstrate:** Real-time audio pipelines, streaming, latency optimization — increasingly asked about in AI engineer interviews.

---

### Architecture

```
[Browser / Mobile App]
        │  WebSocket (audio chunks)
        ▼
[FastAPI + WebSocket Handler]
        │
        ├── [Faster-Whisper STT]  ←── Runs locally (free)
        │         │ transcript
        │         ▼
        ├── [Session Manager]  ←── Supabase (conversation history per session_id)
        │         │ history + transcript
        │         ▼
        ├── [Claude API]  ←── streaming=True, claude-haiku-4-5
        │         │ stream chunks
        │         ▼
        └── [ElevenLabs TTS]  ←── text → audio stream
                  │ audio chunks
                  ▼
[Browser receives audio → plays immediately]
```

**Target Latency:** < 2.5 seconds from end of user speech to first audio byte playing.

### Tech Stack
- **faster-whisper** — STT (runs locally, much faster than OpenAI Whisper API)
- **Claude API (haiku-4-5)** — LLM, streaming enabled
- **ElevenLabs API** — TTS (clear, professional voice; use free tier 10k chars/month for dev)
- **FastAPI + WebSockets** — Real-time audio pipeline
- **Supabase** — Session storage (conversation history, user profile)
- **React + Web Audio API** — Browser frontend with mic access and audio playback
- **Redis (optional)** — In-memory session state for lower latency than Supabase on every turn
- **Docker + Render** — Deployment

### What to Actually Build

**System Prompt (The Key Differentiator):**
```
You are a medical intake assistant for a clinic. Your job is to collect patient
information before their appointment in a calm, professional, empathetic manner.

Collect in order: (1) chief complaint, (2) symptom duration and severity 1-10,
(3) relevant medical history, (4) current medications, (5) allergies.

Ask one question at a time. Keep questions short. Do not diagnose or give medical
advice. When all 5 areas are covered, summarize and confirm with the patient.

Output the final structured summary as JSON when the conversation ends.
Session context: [injected from Supabase]
```

**WebSocket Flow:**
```python
@app.websocket("/ws/{session_id}")
async def voice_session(websocket: WebSocket, session_id: str):
    await websocket.accept()
    while True:
        audio_bytes = await websocket.receive_bytes()
        transcript = await stt_service.transcribe(audio_bytes)
        history = await session_service.get_history(session_id)
        response_stream = claude_service.stream_response(transcript, history)
        audio_stream = elevenlabs_service.stream_tts(response_stream)
        async for audio_chunk in audio_stream:
            await websocket.send_bytes(audio_chunk)
        await session_service.save_turn(session_id, transcript, full_response)
```

**Session Schema:**
```sql
create table voice_sessions (
  id uuid primary key default gen_random_uuid(),
  session_id text not null,
  user_message text,
  assistant_message text,
  created_at timestamptz default now()
);
```

### Production Touches
- Silence detection on client side (don't send empty audio)
- Interrupt handling (user can speak while coach is talking)
- Session timeout cleanup (delete old sessions after 24h)
- Token limit guard (truncate history if it approaches 8k tokens)
- Latency logging per turn (STT ms + LLM ms + TTS ms)

### What This Proves on Resume
"Built a real-time voice AI patient intake assistant with sub-2.5s latency using faster-whisper STT, Claude streaming, and ElevenLabs TTS over WebSockets. Produces structured JSON intake summaries. Session history persisted in Supabase. Pipeline reusable for any voice-first workflow."

---

## Project 6: Offline AI App
**Build Time: 5–7 days | Industry Demand: ENTERPRISE DIFFERENTIATOR | Build Last**

### The One Use Case
A factory floor worker at a manufacturing plant can query equipment manuals, maintenance SOPs, and safety guidelines through a simple chat interface — running fully on a local machine with no internet connection, because factory floors often have no reliable connectivity and can't send proprietary machine specs to a cloud API.

**Industries this applies to:** Manufacturing (SOPs + manuals), Government/Defence (classified document Q&A), Hospitals (offline clinical reference), Legal firms (client data cannot leave premises) — the docker-compose ships identically, only the documents loaded change.

**What you demonstrate:** You understand on-premise AI deployment, a hard requirement for manufacturing, government, and BFSI enterprise clients in India.

---

### Architecture

```
[Docker Container — runs on client machine or private server]
        │
        ├── [Ollama]  ←── Serves Gemma 2 9B or Llama 3.1 8B locally
        │       │
        ├── [FastAPI Backend]
        │       ├── /upload   → PDF parsing → text extraction
        │       ├── /summarize → Ollama API call → streaming response
        │       └── /chat      → multi-turn with document context
        │
        └── [React Frontend]  ←── Vite + Tailwind, served by FastAPI static files
                │
                └── PDF viewer + chat interface
```

### Tech Stack
- **Ollama** — Local model serving (Gemma 2 9B or Llama 3.1 8B — both run on 8GB VRAM or CPU with slower speed)
- **pymupdf (fitz)** — PDF text extraction (better than pypdf for complex layouts)
- **FastAPI** — Backend (serves both API and static React files)
- **React + Vite** — Frontend (built and embedded in Docker image)
- **Docker + docker-compose** — The entire app ships as ONE docker-compose.yml
- **No external API calls** — This is the entire point

### What to Actually Build

**docker-compose.yml (the key deliverable):**
```yaml
version: '3.8'
services:
  ollama:
    image: ollama/ollama
    volumes:
      - ollama_models:/root/.ollama
    ports:
      - "11434:11434"
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              capabilities: [gpu]   # Optional GPU passthrough

  backend:
    build: ./backend
    environment:
      - OLLAMA_URL=http://ollama:11434
      - MODEL_NAME=gemma2:9b
    ports:
      - "8000:8000"
    depends_on:
      - ollama

  model-puller:
    image: ollama/ollama
    entrypoint: ["ollama", "pull", "gemma2:9b"]
    depends_on:
      - ollama

volumes:
  ollama_models:
```

**Single install command for client:**
```bash
git clone your-repo && cd offline-ai-app && docker-compose up -d
# Open browser at localhost:8000 — done.
```

**Three FastAPI Endpoints:**
- `POST /upload` — Accept PDF, extract text with pymupdf, store in-memory (or SQLite)
- `POST /summarize` — Send extracted text + prompt to Ollama, stream response
- `POST /chat` — Multi-turn conversation with document as context (simple sliding window)

### Production Touches
- Streaming responses (SSE) so the UI shows text as it generates
- Document stored in SQLite (file-based, no separate DB needed for offline)
- Model download handled by docker-compose on first run
- Health check: backend pings Ollama before accepting requests
- `install.sh` script for non-technical users

### What This Proves on Resume
"Built a fully offline AI document assistant shipping as a single docker-compose file. Uses Ollama + Gemma 2 9B for on-premise inference — zero cloud calls. Targeted at manufacturing and government clients with data residency or connectivity constraints. One-command install."

---

## Project 7: PDF AI Chatbot
**Build Time: 6–8 days | Industry Demand: UNIVERSAL BASELINE | Build Last**

### The One Use Case
A researcher or product manager uploads 2–3 academic papers or competitor analysis reports and has a live multi-turn conversation — asking the AI to compare findings across documents, explain specific sections, and cite the exact page it's drawing from.

**Industries this applies to:** Research & Academia (literature review), Product teams (competitive analysis), Legal (contract comparison), HR (policy document Q&A), Consulting (RFP and report analysis) — same architecture, any PDF content.

**What you demonstrate:** Clean full-stack product thinking, streaming UX, smart context window management, and file handling — the combination every company asks for in AI engineer interviews as a baseline proof of competence. The differentiator is not the chat itself, it's the production details: page citations, large PDF handling without breaking, and a polished split-pane UI.

**Why this is different from Project 1 (RAG):** RAG is a knowledge base — many documents, semantic search, batch evals. This is session-scoped: one user, one session, 1–5 documents, real-time conversational UI. The core engineering challenge is context window management for large PDFs, not vector retrieval.

---

### Architecture

```
[React Frontend]
   ├── Left Panel:  PDF Viewer (react-pdf) + page navigation
   └── Right Panel: Chat interface with streaming responses

        │  REST + SSE (Server-Sent Events for streaming)
        ▼

[FastAPI Backend]
   │
   ├── POST /sessions          → Create a new chat session
   ├── POST /sessions/{id}/upload  → Upload PDF(s), parse, store
   ├── POST /sessions/{id}/chat    → Send message, stream response
   └── GET  /sessions/{id}/history → Load past messages

        │
        ├── [PDF Parser — pymupdf]
        │      └── Extract text per page + metadata (page_count, file_size)
        │
        ├── [Context Manager]  ←── THE KEY COMPONENT
        │      ├── Small PDF (< 30 pages):  inject full text into prompt
        │      ├── Medium PDF (30–100 pages): sliding window around cited pages
        │      └── Large PDF (> 100 pages):  lightweight embedding + top-k retrieval
        │
        ├── [Claude API — claude-sonnet-4-6, streaming=True]
        │      └── System prompt forces page citation in every answer
        │
        └── [Supabase]
               ├── sessions table
               ├── documents table (text per page stored as JSONB)
               └── messages table (full conversation history)
```

---

### Tech Stack
- **FastAPI** — Backend with SSE streaming support
- **pymupdf (fitz)** — PDF parsing (handles scanned PDFs better than pypdf; extracts text per page)
- **Claude API (claude-sonnet-4-6)** — LLM with streaming (sonnet over haiku here because document reasoning needs more capability)
- **LangSmith** — Trace every chat turn (same setup as all other projects)
- **Supabase** — Sessions, document pages as JSONB, message history
- **React + Vite + Tailwind** — Frontend
- **react-pdf** — Inline PDF viewer in browser (no iframe, no downloads)
- **Docker + Render** — Deployment

---

### What to Actually Build

**Supabase Schema:**
```sql
create table chat_sessions (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz default now(),
  title text,                          -- Auto-generated from first doc filename
  total_pages int default 0
);

create table session_documents (
  id uuid primary key default gen_random_uuid(),
  session_id uuid references chat_sessions(id) on delete cascade,
  filename text not null,
  page_count int,
  pages jsonb not null,                -- {"1": "page text...", "2": "page text..."}
  uploaded_at timestamptz default now()
);

create table chat_messages (
  id uuid primary key default gen_random_uuid(),
  session_id uuid references chat_sessions(id) on delete cascade,
  role text check (role in ('user', 'assistant')),
  content text not null,
  cited_pages int[] default '{}',      -- Pages referenced by the assistant
  created_at timestamptz default now()
);
```

**The Context Manager (the real engineering here):**
```python
# services/context_manager.py

class ContextManager:
    MAX_TOKENS_SMALL  = 30_000   # Inject full doc
    MAX_TOKENS_MEDIUM = 80_000   # Sliding window
    # Above 80k tokens → lightweight embedding retrieval

    def build_context(
        self,
        documents: list[DocumentPages],
        conversation_history: list[Message],
        user_query: str
    ) -> tuple[str, str]:
        """
        Returns (system_prompt, context_block) based on document size.
        Always tells the model which pages are available.
        """
        total_chars = sum(
            sum(len(text) for text in doc.pages.values())
            for doc in documents
        )

        if total_chars < 120_000:           # ~30k tokens — inject everything
            context = self._full_injection(documents)
            strategy = "full"

        elif total_chars < 320_000:         # ~80k tokens — sliding window
            context = self._sliding_window(documents, user_query)
            strategy = "window"

        else:                               # Large doc — embed + retrieve
            context = self._embed_retrieve(documents, user_query)
            strategy = "retrieval"

        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            strategy=strategy,
            page_index=self._build_page_index(documents)
        )
        return system_prompt, context

    def _build_page_index(self, documents):
        """Gives Claude a map of which pages exist in which document."""
        lines = []
        for doc in documents:
            lines.append(f"Document: {doc.filename} ({doc.page_count} pages)")
        return "\n".join(lines)
```

**System Prompt (forces page citations):**
```python
SYSTEM_PROMPT_TEMPLATE = """
You are a document analysis assistant. You answer questions based ONLY on the
uploaded documents. For every claim or piece of information you provide,
you MUST cite the source like this: [Doc: filename.pdf, Page: N]

If you cannot find the answer in the provided documents, say so clearly.
Do not hallucinate or use external knowledge.

Available documents:
{page_index}

Retrieval strategy used: {strategy}
"""
```

**Streaming Chat Endpoint:**
```python
@router.post("/sessions/{session_id}/chat")
async def chat(session_id: str, body: ChatRequest):
    session = await get_session(session_id)
    documents = await get_session_documents(session_id)
    history = await get_message_history(session_id, limit=10)  # last 10 turns

    system_prompt, context = context_manager.build_context(
        documents, history, body.message
    )

    messages = build_messages(history, context, body.message)

    async def stream_response():
        full_response = ""
        cited_pages = []

        async with claude_client.messages.stream(
            model="claude-sonnet-4-20250514",
            max_tokens=2048,
            system=system_prompt,
            messages=messages,
        ) as stream:
            async for text in stream.text_stream:
                full_response += text
                yield f"data: {json.dumps({'type': 'text', 'content': text})}\n\n"

        # Extract cited pages from response
        cited_pages = extract_page_citations(full_response)

        # Save to Supabase
        await save_message(session_id, "user", body.message, [])
        await save_message(session_id, "assistant", full_response, cited_pages)

        yield f"data: {json.dumps({'type': 'done', 'cited_pages': cited_pages})}\n\n"

    return StreamingResponse(stream_response(), media_type="text/event-stream")
```

**React Frontend — Key UX Details:**
```
Split-pane layout:
┌─────────────────────────┬──────────────────────────┐
│   PDF VIEWER            │   CHAT                   │
│                         │                          │
│  [Upload PDF button]    │  [Message history]       │
│                         │                          │
│  ┌─────────────────┐   │  User: What is the net   │
│  │                 │   │  profit for FY24?         │
│  │   PDF renders   │   │                          │
│  │   inline here   │   │  AI: The net profit for  │
│  │                 │   │  FY24 was ₹42.3L         │
│  └─────────────────┘   │  [Doc: report.pdf, P.8]  │
│                         │                          │
│  Page: [  3  ] / 24    │  ← Citation is clickable │
│  ← cited page jumps    │    jumps PDF to page 8   │
│    to that page        │                          │
│                         │  [Type your question...] │
└─────────────────────────┴──────────────────────────┘
```

The **clickable citation → jump to page** interaction is what makes this memorable in a demo. When the AI says `[Doc: report.pdf, Page: 8]`, the user clicks it and the left PDF viewer jumps to page 8. This takes 20 lines of React but looks incredibly polished.

**React implementation of the citation jump:**
```jsx
// Parse citations from AI response and make them clickable
function CitationLink({ page, filename, onJumpToPage }) {
  return (
    <button
      onClick={() => onJumpToPage(page)}
      className="inline-flex items-center px-2 py-0.5 rounded bg-blue-100
                 text-blue-700 text-xs font-medium hover:bg-blue-200 cursor-pointer"
    >
      📄 {filename}, Page {page}
    </button>
  );
}

// In the message renderer — replace [Doc: X, Page: N] with the component
function renderMessageWithCitations(text, onJumpToPage) {
  const citationRegex = /\[Doc: (.+?), Page: (\d+)\]/g;
  // Replace with <CitationLink> components
}
```

### Production Touches
- **Multi-file upload** — support uploading 2–3 PDFs per session (e.g., ITR + balance sheet together)
- **Session persistence** — user can close the tab and resume the conversation
- **Message streaming with visible cursor** — standard UX expectation now
- **File size guard** — reject PDFs over 50MB with a clear error (not a 500)
- **Page-level text caching** — once parsed, pages stored in Supabase JSONB so re-upload isn't needed on page refresh
- **Token usage logging** — log input/output tokens per message turn to Supabase (shows cost awareness)
- **Session title auto-generation** — after first message, call Claude to generate a 5-word session title (background task, not blocking)
- **GitHub Actions** — lint → test → Docker build → Render deploy on push to main

### What This Proves on Resume
"Built a production multi-PDF chatbot with smart context window management (full injection / sliding window / embedding retrieval based on document size), streaming responses, and clickable page citations. Multi-document sessions persisted in Supabase. Deployed on Render with LangSmith observability. Applicable to research, legal, consulting, and product use cases."

---

## Timeline: 12 Weeks to All 7 Projects

| Week | Project | Milestone |
|---|---|---|
| 1 | Infrastructure | GitHub mono-repo, Supabase setup, LangSmith account, Docker baseline |
| 2–3 | RAG + Evals | Working pipeline + Ragas eval table + deployed on Render |
| 4 | MCP Server | 4 tools working + tested with Claude Desktop + deployed |
| 5–7 | Multi-Agent | LangGraph graph working + streaming API + deployed |
| 7–8 | Fine-Tuned Model | Trained on Colab + benchmark table + Ollama serving |
| 9 | Voice AI | WebSocket pipeline + deployed + latency benchmark |
| 10 | Offline App | docker-compose one-liner + documented + deployed |
| 11–12 | PDF AI Chatbot | Split-pane UI + streaming + citation jump + deployed |

---

## Skills You'll Have After All 7 (Resume Checklist)

**From the Tooling Checklist — What You'll Have Covered:**

| Skill | Covered By |
|---|---|
| Python (clean, modular) | Every project — enforced by project structure |
| HuggingFace Transformers | Project 4 (fine-tuning) |
| FastAPI | Every project |
| Docker | Every project |
| PostgreSQL / pgvector | Projects 1, 2, 3, 5 |
| Vector Databases | Project 1 (pgvector) |
| Git + GitHub Actions (CI/CD) | Every project |
| LangChain / LangGraph | Projects 1 and 3 |
| Claude API | Projects 1, 2, 3, 5, 7 |
| MLOps (evals, monitoring, experiment tracking) | Projects 1 and 4 |
| Streaming (SSE + WebSocket) | Projects 5 and 7 |
| File handling + PDF parsing | Projects 6 and 7 |
| Redis | Optional in Project 5 |
| Cloud deployment | Every project (Render/Railway) |
| PyTorch / model training | Project 4 |

**Skills that differentiate you specifically:**
- Ragas evals (most candidates skip this)
- LangGraph (not just LangChain)
- MCP server (very few people have built one)
- Benchmark tables with real numbers
- LangSmith traces (shows observability mindset)
- docker-compose production patterns

---

## The Portfolio README Strategy

Every project needs a README that answers these in order:

1. **What problem does this solve?** (one sentence, name the real user)
2. **Architecture diagram** (ASCII or draw.io export — not optional)
3. **How to run it locally** (3 commands max: clone, env setup, docker-compose up)
4. **Key technical decisions** (why pgvector over Pinecone, why LangGraph over LCEL, etc.)
5. **Evaluation results** (benchmark table, Ragas scores, latency numbers)
6. **Live demo link** (Render/Railway URL)

This README format is what a senior engineer reads in 2 minutes and decides whether to call you.

---

## GitHub Profile Setup

Pin these 6 repos. For each pinned repo, the one-line description should include the key technology and the real use case:

```
✅ rag-legal-search — RAG pipeline with Ragas evals for law firm case law Q&A. pgvector + LangSmith + Claude.
✅ ecommerce-ops-mcp — MCP server exposing order, inventory, and returns data as Claude-callable tools. FastMCP + Supabase.
✅ insurance-claim-agents — LangGraph multi-agent claim investigation. Planner + Researcher + Writer + human-in-the-loop.
✅ product-classifier-finetuned — QLoRA fine-tuned Llama 3 8B for e-commerce product categorization. 84% exact match vs 54% baseline.
✅ healthcare-voice-intake — Real-time voice patient intake assistant. Whisper + Claude + ElevenLabs, <2.5s latency, structured JSON output.
✅ offline-ai-factory — Fully offline factory floor SOP assistant. Ollama + Gemma 2, ships as docker-compose, no internet required.
✅ pdf-research-chat — Multi-PDF chatbot with streaming, clickable page citations, and smart context window management. React + FastAPI.
```

---

*Total time investment: ~12 weeks part-time (~3–4 hours/day). By week 12, you have 7 production-deployed projects, a GitHub profile that shows up in recruiter searches, and real answers to "describe a production system you've built" for every interview question you'll face.*
