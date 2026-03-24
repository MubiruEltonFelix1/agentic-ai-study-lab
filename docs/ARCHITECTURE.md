# Architecture Guide

## Purpose

This project implements an educational AI-agent pipeline with explicit modular boundaries so each stage can be inspected, replaced, or extended independently.

Primary goals:

1. Keep the control flow transparent for coursework/demo scenarios.
2. Separate orchestration logic from tool logic and prompt logic.
3. Provide graceful fallback behavior when model output is imperfect.

## End-to-end flow

At runtime, the agent executes this sequence:

1. Validate environment configuration and initialize the LLM.
2. Generate a short planning note from a seed topic.
3. Select 3 related AI topics.
4. Retrieve Wikipedia summaries for each selected topic.
5. Summarize each topic into 2-3 bullets.
6. Generate a practical learning path from all topic bullets.
7. Print a memory transcript of all major interactions.

## Component map

### Entry points

- `run_agent.py`
  - Primary entry point for the modular architecture.
  - Constructs and runs the orchestrator.
- `single_file_agent.py`
  - Compact end-to-end reference implementation in one file.

### Runtime configuration

- `src/config.py`
  - Loads environment variables via `python-dotenv`.
  - Defines model defaults (`OPENAI_MODEL`, `TEMPERATURE`).
  - Validates required secret (`OPENAI_API_KEY`).

### Orchestration layer

- `src/agent/orchestrator.py`
  - Coordinates all execution stages.
  - Owns lifecycle of LLM, memory, selector, retriever, summarizer, planner.
  - Emits structured console output per step.

### Agent subcomponents

- `src/agent/topic_selector.py`
  - Requests related topics from the LLM.
  - Expects JSON list output and applies fallback parsing when needed.
- `src/agent/summarizer.py`
  - Converts source context into beginner-friendly bullet points.
  - Uses deterministic fallback bullets if formatting expectations are not met.
- `src/agent/planner.py`
  - Generates a numbered learning path and mini-project idea.
- `src/agent/memory_store.py`
  - Lightweight in-memory transcript store.
  - Captures `User` and `Agent` entries after each stage.

### Tooling and presentation

- `src/tools/wikipedia_tool.py`
  - Wrapper around `wikipedia` package summary retrieval.
  - Handles disambiguation and missing-page errors gracefully.
- `src/utils/console.py`
  - Consistent terminal formatting for steps and detail blocks.

## Data contracts

Key in-memory structures passed between modules:

- Related topics: `List[str]`
- Raw retrieved knowledge: `Dict[str, str]` mapping topic -> source summary
- Bullet summaries: `Dict[str, List[str]]` mapping topic -> bullet lines
- Final learning path: `str`
- Memory transcript: `List[str]` (rendered as newline-joined output)

## Sequence summary

`seed_topic` -> `TopicSelector` -> `WikipediaSearchTool` -> `TopicSummarizer` -> `LearningPathPlanner` -> `AgentMemoryStore.dump()`

## Reliability strategy

The architecture favors predictable behavior in demo settings:

1. Topic selection has JSON parsing fallback.
2. Summarization has fallback bullets.
3. Wikipedia retrieval has explicit exception handling.
4. Memory transcript provides observability for each stage.

## Trade-offs

- Strength: modular, readable, easy to evaluate in academic settings.
- Strength: quick to extend with additional tools/components.
- Limitation: no persistent memory backend.
- Limitation: no automated tests yet.
- Limitation: quality and latency depend on API/network response.

## Compatibility notes

- Recommended Python: 3.10-3.13.
- Python 3.14 may surface LangChain compatibility warnings related to Pydantic v1 internals.
- Project avoids deprecated `langchain.memory` dependency by using an internal memory store.

## Extension points

Suggested high-impact extension areas:

1. Add retrievers in `src/tools` (arXiv, local PDFs, web search).
2. Add post-processing modules (quiz generation, revision plans).
3. Add persistence layer for memory snapshots.
4. Add validation tests for parser and fallback behavior.
