# Agentic AI Study Lab

Agentic AI Study Lab is my hands-on experiment in building a small but realistic learning assistant that behaves like an agent instead of a one-shot chatbot. Rather than only answering one prompt, the system runs a multi-stage workflow: it plans, chooses related topics, gathers context, synthesizes notes, and then proposes what to learn next.

I built this lab to make the internal reasoning pipeline visible for coursework and demos. Each stage is intentionally separated into modules so I can explain, test, and improve the behavior one component at a time.

## What this lab is really about

At its core, this repository explores a practical question: how do we move from simple prompt-response interaction to structured, tool-using, memory-aware learning workflows? The project uses a seed topic such as Artificial Intelligence and turns it into a guided study session with clear intermediate artifacts.

The lab is not trying to be a production tutoring platform yet. It is designed as an educational architecture where every decision is inspectable: what topic was selected, what source was retrieved, how summaries were formed, and how the final learning path was assembled.

## What makes it agentic

The key idea is controlled sequencing. The orchestrator coordinates specialized components, each with a narrow responsibility, and stores outputs in memory after every stage. This gives the agent continuity between steps and makes the run traceable from start to finish. In practice, this means the system can justify where its study plan came from instead of returning a single opaque response.

## Inside one run

A normal run begins with a planning note for the seed topic, then expands into three related subtopics. For each subtopic, the retriever fetches Wikipedia context, the summarizer compresses it into beginner-friendly bullets, and the planner converts all collected notes into a numbered learning sequence with a mini-project direction. At the end, the memory transcript is printed so the complete reasoning trail is visible.

## Why this project is useful

This project demonstrates the full agent loop clearly, uses a modular architecture that is easier to maintain than a monolithic script, includes fallback behavior for malformed model output, and provides both modular and single-file implementations for learning and comparison.

## Repository highlights

The repository includes two execution styles: a modular architecture for extension work and a single-file script for quick comparison. It also includes focused documentation in the docs folder, so architecture and run instructions are separated from the main overview.

### Module tour

| Module | Role in the pipeline | Why it matters |
| --- | --- | --- |
| src/agent/orchestrator.py | Coordinates end-to-end flow | Keeps the workflow deterministic and easy to follow |
| src/agent/topic_selector.py | Selects related topics from seed input | Expands scope from one topic to a study map |
| src/tools/wikipedia_tool.py | Retrieves background context | Grounds outputs in external source material |
| src/agent/summarizer.py | Converts source text into bullets | Produces compact notes for revision |
| src/agent/planner.py | Builds numbered learning path | Turns notes into an actionable sequence |
| src/agent/memory_store.py | Stores stage-by-stage transcript | Preserves observability across the run |
| single_file_agent.py | Monolithic reference version | Useful for quick demos and architecture comparison |

## Repository layout

```text
agentic-ai-study-lab/
  .env.example
  .gitignore
  requirements.txt
  run_agent.py
  single_file_agent.py
  docs/
    ARCHITECTURE.md
    RUN_GUIDE.md
  src/
    config.py
    agent/
      orchestrator.py
      memory_store.py
      planner.py
      summarizer.py
      topic_selector.py
    tools/
      wikipedia_tool.py
    utils/
      console.py
```

## Prerequisites

Use Python 3.10-3.13 (recommended), an OpenAI API key, and an active internet connection for both OpenAI API calls and Wikipedia retrieval.

Python 3.14 note: the project can start, but current LangChain internals may emit compatibility warnings related to Pydantic v1.

## Quick start

1. Create and activate a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Create local environment variables.

```powershell
Copy-Item .env.example .env
```

4. Set your API key in `.env`.

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

5. Run the modular implementation.

```powershell
python run_agent.py
```

Optional: run the single-file version.

```powershell
python single_file_agent.py
```

## Runtime stages

1. Planning and reasoning note.
2. Related topic selection.
3. Wikipedia retrieval per topic.
4. Topic summarization into bullets.
5. Learning path generation.
6. Memory snapshot output.

## Configuration

Environment variables are loaded in `src/config.py`.

The required variable is OPENAI_API_KEY for authentication, and OPENAI_MODEL is optional with a default value of gpt-4o-mini.

## Known limitations

Memory is currently in-process only, automated tests are not yet included, and output quality can vary with API and network conditions.

## Documentation

Architecture details are in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and setup plus operations are in [docs/RUN_GUIDE.md](docs/RUN_GUIDE.md).

## Extension roadmap

Natural next steps include adding more retrieval tools such as arXiv or local-document loaders, supporting CLI arguments for custom seed topics, adding tests for selector/parser fallback behavior, and introducing pluggable memory backends such as SQLite or Redis.
