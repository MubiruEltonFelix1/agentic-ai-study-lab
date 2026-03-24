# Agentic AI Study Lab

Agentic AI Study Lab is a modular Python project that demonstrates a simple but realistic AI-agent workflow for learning support. The agent plans, gathers external knowledge from Wikipedia, summarizes it into beginner-friendly bullets, and proposes a practical learning path.

This project is designed for demos, coursework, and iterative extension.

## Key capabilities

- LLM-driven planning and reasoning with ChatOpenAI
- Automatic selection of related AI subtopics
- Tool usage through Wikipedia retrieval
- Structured summarization into concise study bullets
- Learning path generation from gathered evidence
- Multi-step memory transcript for transparent execution
- Clean orchestration with separable modules

## Project structure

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
      topic_selector.py
      summarizer.py
      planner.py
    tools/
      wikipedia_tool.py
    utils/
      console.py
```

## Prerequisites

- Python 3.10 to 3.13 recommended
- OpenAI API key
- Internet access for API and Wikipedia lookups

Note: Python 3.14 can run parts of the stack, but current LangChain dependency paths may emit compatibility warnings.

## Installation

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a local environment file from [.env.example](.env.example):

```bash
copy .env.example .env
```

4. Set your key in .env:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Run options

Modular version:

```bash
python run_agent.py
```

Single-file version:

```bash
python single_file_agent.py
```

## Runtime flow

1. Agent writes a short planning note.
2. Agent selects 3 related topics.
3. Agent retrieves Wikipedia summaries.
4. Agent produces 2 to 3 bullets per topic.
5. Agent generates a learning sequence and mini-project direction.
6. Agent prints memory snapshot for traceability.

## Push to GitHub safely

Yes, this repository is suitable to publish once secrets are kept local.

- Keep .env local only.
- Ensure your API key never appears in tracked files.
- Rotate keys immediately if exposed.
- Use [.gitignore](.gitignore) to prevent accidental secret commits.

## Documentation index

- Architecture details: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- Setup and execution guide: [docs/RUN_GUIDE.md](docs/RUN_GUIDE.md)

## Extension ideas

- Add new retrievers in src/tools (arXiv, YouTube transcripts, local notes).
- Add new agent tasks in src/agent (quiz generation, flashcards, revision plans).
- Persist memory in a database for long-running study sessions.
- Add CLI arguments for custom seed topics.
