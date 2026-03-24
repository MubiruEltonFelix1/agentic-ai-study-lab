# Run Guide

This guide walks through setup, execution, verification, and troubleshooting for the Agentic AI Study Lab.

## 1) Environment requirements

- Python 3.10-3.13 recommended.
- Internet connection.
- Valid OpenAI API key.

Note on Python 3.14: it can execute the project, but LangChain may show compatibility warnings related to Pydantic v1 internals.

## 2) Initial setup

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create local environment configuration:

```powershell
Copy-Item .env.example .env
```

Open `.env` and set your values:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## 3) Running the project

Modular architecture run:

```powershell
python run_agent.py
```

Single-file reference run:

```powershell
python single_file_agent.py
```

## 4) What successful output looks like

You should see six step sections in order:

1. Agent planning and reasoning.
2. Selecting related topics.
3. Retrieving Wikipedia summaries.
4. Summarizing each topic into bullets.
5. Building a recommended learning path.
6. Printing memory snapshot.

## 5) Quick verification checklist

After execution, confirm:

1. Three related topics are shown.
2. Each topic has 2-3 bullets.
3. A numbered learning path is printed.
4. Final memory snapshot includes all stages.

## 6) Troubleshooting

### Error: OPENAI_API_KEY not found

Cause: `.env` missing or variable not set.

Fix:

1. Confirm `.env` exists in project root.
2. Confirm it contains `OPENAI_API_KEY=...`.
3. Restart terminal/session and rerun.

### Warning: Pydantic v1 / Python 3.14 compatibility

Cause: current LangChain internals still reference compatibility layers.

Fix options:

1. Use Python 3.12 or 3.13 (recommended).
2. Continue on 3.14 if warnings are acceptable for your coursework/demo.

### Wikipedia disambiguation or missing-page results

Cause: broad or ambiguous topic names.

Fix:

1. Use more specific seed topics.
2. Rerun to allow alternate resolution.

### Slow or variable response quality

Cause: API/network/model variability.

Fix:

1. Retry the run.
2. Keep prompts concise.
3. Ensure stable network connectivity.

## 7) Safe GitHub publishing checklist

Before pushing publicly:

1. Ensure `.env` is excluded by `.gitignore`.
2. Ensure no keys exist in committed files/history.
3. Keep `.env.example` placeholder-only.
4. If a key was exposed, revoke and regenerate it immediately.

## 8) Suggested next operational improvements

1. Add CLI argument support for custom seed topics.
2. Add automated tests for topic parsing fallback behavior.
3. Add a persistent memory backend for longer study sessions.
