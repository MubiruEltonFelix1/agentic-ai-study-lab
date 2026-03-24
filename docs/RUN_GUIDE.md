# Run Guide

## Recommended environment

- Python 3.10 to 3.13
- Active internet connection
- Valid OpenAI API key

The project may run on Python 3.14, but some LangChain internals can emit compatibility warnings.

## Setup steps

1. Open a terminal in the repository root.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create local environment config from [.env.example](../.env.example):

```bash
copy .env.example .env
```

5. Add your API key in .env:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Run the modular app

```bash
python run_agent.py
```

## Run the single-file app

```bash
python single_file_agent.py
```

## Expected terminal sequence

1. Agent planning and reasoning
2. Topic selection
3. Wikipedia retrieval
4. Topic bullet summarization
5. Learning path generation
6. Memory snapshot

## Common issues and fixes

- Missing API key error
	- Cause: OPENAI_API_KEY not found by runtime.
	- Fix: ensure .env exists in repository root and contains OPENAI_API_KEY.

- Wikipedia lookup errors
	- Cause: ambiguous query or missing page.
	- Fix: retry with a more specific seed topic.

- Slow or inconsistent LLM responses
	- Cause: network/API variability.
	- Fix: rerun or reduce prompt complexity.

## GitHub publication checklist

Before pushing:

1. Confirm .env is not tracked by Git.
2. Confirm no API keys exist in committed files.
3. Keep [.env.example](../.env.example) with placeholders only.
4. Commit [.gitignore](../.gitignore) first to protect local secrets.

This project is safe to publish publicly when these checks pass.
