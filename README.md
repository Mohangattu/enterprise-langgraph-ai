# Enterprise Hierarchical Multi-Agent AI Assistant

A multi-agent AI system built with **LangGraph** that simulates an enterprise organizational structure. A CEO supervisor coordinates specialized departments, each with their own supervisor and worker agents.

## Architecture

```
User Query
    │
    ▼
CEO Supervisor
    ├── Research Department
    │       ├── Research Supervisor
    │       ├── Web Agent
    │       └── Documentation Agent
    │
    └── Coding Department
            ├── Coding Supervisor
            ├── Python Agent
            └── Java Agent
```

### How It Works

1. The **CEO Supervisor** receives the user query and decides which department to route it to.
2. The selected **Department Supervisor** coordinates its own worker agents to handle the task.
3. Workers produce a draft that gets refined through iterations until the supervisor is satisfied.
4. The final output is returned to the CEO, which assembles the overall response.

## Project Structure

```
entriprice project/
├── app.py                          # Entry point (CLI loop)
├── agents.py                       # CEO supervisor + department executors
├── state.py                        # CEOState TypedDict
├── models.py                       # CEODecision Pydantic model
├── prompts.py                      # CEO supervisor prompt
├── registry.py                     # Department registry
├── config.py                       # LLM configuration (Groq)
│
├── graphs/
│   └── ceo_graph.py                # Top-level LangGraph CEO graph
│
└── departments/
    ├── research/
    │   ├── agents.py               # Research supervisor + web + documentation agents
    │   ├── graph.py                # Research department LangGraph graph
    │   ├── state.py                # ResearchState TypedDict
    │   ├── models.py               # ResearchDecision Pydantic model
    │   ├── prompt.py               # Research prompts + agent descriptions
    │   └── registry.py             # Research agent registry
    │
    └── coding/
        ├── agents.py               # Coding supervisor + python + java agents
        ├── graph.py                # Coding department LangGraph graph
        ├── state.py                # CodingState TypedDict
        ├── models.py               # CodingDecision Pydantic model
        ├── prompts.py              # Coding prompts + agent descriptions
        └── registry.py             # Coding agent registry
```

## Setup

### Prerequisites

- Python 3.10+
- A [Groq API key](https://console.groq.com/)

### Installation

```bash
# Clone the repository
git clone https://github.com/Mohangattu/Enterprise-Hierarchical-Multi-Agent-AI-Assistant.git
cd Enterprise-Hierarchical-Multi-Agent-AI-Assistant

# Install dependencies
pip install langgraph langchain-groq python-dotenv pydantic
```

### Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Run

```bash
python app.py
```

## Departments

### Research Department

Handles research-oriented queries.

| Agent | Responsibility |
|---|---|
| Supervisor | Routes between workers, decides when research is complete |
| Web Agent | Researches technical concepts, technologies, and comparisons |
| Documentation Agent | Organizes and polishes research into professional documentation |

### Coding Department

Handles programming-related queries.

| Agent | Responsibility |
|---|---|
| Supervisor | Routes between workers, decides when the task is complete |
| Python Agent | Generates, debugs, and explains Python code |
| Java Agent | Generates, debugs, and explains Java code |

## Tech Stack

| Library | Purpose |
|---|---|
| [LangGraph](https://github.com/langchain-ai/langgraph) | Multi-agent graph orchestration |
| [LangChain Groq](https://python.langchain.com/docs/integrations/chat/groq) | LLM integration via Groq |
| [Pydantic](https://docs.pydantic.dev/) | Structured output validation |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Environment variable management |

## License

MIT
