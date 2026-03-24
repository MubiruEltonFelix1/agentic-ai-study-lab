# Architecture Notes

## Objective

The system is designed to demonstrate a complete agent loop with clear modular boundaries:

- decide what to learn,
- gather external evidence,
- transform evidence into concise notes,
- produce actionable next steps,
- keep an auditable memory transcript.

## High-level pipeline

1. Initialize runtime configuration and LLM.
2. Generate an initial reasoning note from a seed topic.
3. Select related subtopics.
4. Retrieve source context from Wikipedia.
5. Summarize each topic into compact bullets.
6. Build an ordered learning path.
7. Persist and print memory transcript.

## Component responsibilities

- run_agent.py
	- Entry point for the modular implementation.
	- Instantiates the orchestrator and triggers execution.

- src/config.py
	- Loads environment variables.
	- Exposes model configuration.
	- Validates presence of OPENAI_API_KEY.

- src/agent/orchestrator.py
	- Coordinates the complete sequence.
	- Wires planner, retriever, summarizer, and memory.
	- Handles user-facing execution logging.

- src/agent/topic_selector.py
	- Prompts the LLM to return related topics.
	- Enforces a predictable fallback if output is not valid JSON.

- src/tools/wikipedia_tool.py
	- Retrieves topic summaries from Wikipedia.
	- Handles disambiguation and missing-page errors.

- src/agent/summarizer.py
	- Converts source text into 2 to 3 beginner-friendly bullets.
	- Includes deterministic fallback bullets for reliability.

- src/agent/planner.py
	- Produces a numbered learning progression.
	- Appends a mini-project direction for applied learning.

- src/agent/memory_store.py
	- Stores interaction steps in a lightweight in-memory transcript.
	- Provides complete dump for traceability and demos.

- src/utils/console.py
	- Standardizes step and detail printing output.

## Data flow

Seed Topic -> Topic Selection -> Wikipedia Retrieval -> Bullet Summaries -> Learning Path

Memory is updated after each stage so every major decision and output is visible in the final snapshot.

## Design choices

- Modular classes over a monolithic script for maintainability.
- Simple text memory over heavyweight persistence for clarity.
- Defensive fallbacks in LLM output parsing for stable demos.
- Explicit step logging for presentation and grading evidence.

## Execution variants

- Modular path: run_agent.py + src package
- Monolithic path: single_file_agent.py

Both variants implement the same study-assistant behavior, with the modular version recommended for extension.
