# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

A practice repository for exploring LangChain and LLM patterns. No fixed structure yet — add to this file as the project grows.

## Setup

This project has no scaffolding yet. When adding dependencies, prefer:

- Python: `pip install langchain langchain-community langchain-openai` with a `requirements.txt` or `pyproject.toml`
- Node.js: `npm install langchain @langchain/openai` with a `package.json`

## Environment Variables

LangChain typically requires API keys. Store them in a `.env` file (never commit it):

```
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
LANGCHAIN_API_KEY=...        # for LangSmith tracing
LANGCHAIN_TRACING_V2=true
```

Load with `python-dotenv` (Python) or `dotenv` (Node).
