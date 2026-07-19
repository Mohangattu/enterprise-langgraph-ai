# Enterprise LangGraph AI

A production-ready, hierarchical multi-agent AI system built with **LangGraph** and **FastAPI**. The system is organized like a company — a CEO supervisor routes tasks to specialized departments (Research, Coding), each with their own supervisor and agents.

---

## Architecture

```
User Request
    └── CEO Supervisor
            ├── Research Department
            │       ├── Research Supervisor
            │       ├── Web Agent
            │       └── Documentation Agent
            └── Coding Department
                    ├── Coding Supervisor
                    ├── Python Agent
                    └── Java Agent
```

- The **CEO Supervisor** analyzes the query and routes it to the right department.
- Each **department supervisor** breaks the task down further and delegates to specialized agents.
- Departments return their output back to the CEO, which compiles a final response.

---

## Features

- Hierarchical multi-agent orchestration with LangGraph
- FastAPI REST API with Swagger UI (`/docs`)
- Streaming support via `graph.stream()`
- Retry logic with configurable max retries and delay
- Custom exception hierarchy (`LLMError`, `GraphExecutionError`, `DepartmentExecutionError`, etc.)
- Centralized structured logging to console and file
- In-memory checkpointing for conversation threads
- Multi-provider LLM support: Groq, OpenAI, Gemini, Ollama

---

## Project Structure

```
├── api.py                  # FastAPI app and routes
├── app.py                  # CLI entry point (streaming)
├── agents.py               # CEO-level agents
├── config.py               # LLM provider factory
├── models.py               # CEO Pydantic models
├── prompts.py              # CEO prompts
├── registry.py             # Department registry
├── state.py                # CEOState TypedDict
├── requirements.txt
│
├── core/
│   ├── checkpoint.py       # LangGraph MemorySaver
│   ├── exceptions.py       # Custom exception classes
│   ├── logger.py           # Logging setup
│   ├── middleware.py       # FastAPI middleware (placeholder)
│   ├── retry.py            # Retry decorator
│   ├── settings.py         # Env-based settings
│   ├── streaming.py        # graph.stream() helper
│   └── utils.py
│
├── departments/
│   ├── research/
│   │   ├── agents.py       # Web + Documentation agents
│   │   ├── graph.py        # Research LangGraph
│   │   ├── models.py
│   │   ├── prompt.py
│   │   ├── registry.py
│   │   └── state.py
│   └── coding/
│       ├── agents.py       # Python + Java agents
│       ├── graph.py        # Coding LangGraph
│       ├── models.py
│       ├── prompts.py
│       ├── registry.py
│       └── state.py
│
├── graphs/
│   └── ceo_graph.py        # Top-level CEO graph
│
├── schemes/
│   ├── request.py          # ChatRequest schema
│   └── response.py         # ChatResponse schema
│
├── services/
│   └── chat_services.py    # Business logic layer
│
└── logs/                   # Runtime log files (gitignored)
```

---

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/Mohangattu/enterprise-langgraph-ai.git
cd enterprise-langgraph-ai
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure environment**

Copy the example below into a `.env` file in the project root:

```env
LLM_PROVIDER=groq          # groq | openai | gemini | ollama

GROQ_API_KEY=your_key_here
GROQ_MODEL=llama-3.3-70b-versatile

OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o

GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.5-pro

OLLAMA_MODEL=llama3.1
OLLAMA_BASE_URL=http://localhost:11434

TEMPERATURE=0
MAX_TOKENS=4096
MAX_RETRIES=3
RETRY_DELAY=1.0

LOG_LEVEL=INFO
LOG_FILE=logs/application.log

HOST=0.0.0.0
PORT=8000
DEBUG=True
```

---

## Running

**API Server**
```bash
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

Then open:
- `http://localhost:8000` — health check
- `http://localhost:8000/docs` — Swagger UI to test `/chat`

**CLI (streaming)**
```bash
python app.py
```

---

## API

### `POST /chat`

**Request**
```json
{
  "thread_id": "user_123",
  "query": "Explain how transformers work"
}
```

**Response**
```json
{
  "response": "..."
}
```

---

## LLM Providers

Switch providers by changing `LLM_PROVIDER` in `.env` — no code changes needed.

| Provider | Env Key | Default Model |
|----------|---------|---------------|
| `groq` | `GROQ_API_KEY` | `llama-3.3-70b-versatile` |
| `openai` | `OPENAI_API_KEY` | `gpt-4o` |
| `gemini` | `GEMINI_API_KEY` | `gemini-2.5-pro` |
| `ollama` | — | `llama3.1` |
