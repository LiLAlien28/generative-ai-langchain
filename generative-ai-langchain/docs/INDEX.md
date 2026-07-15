# 📖 Documentation Index

Welcome to the docs for the *Generative AI using LangChain* companion repo.
Use this page to find your way around.

## Navigation

- [Getting Started](GETTING_STARTED.md) — install, configure, run your first script
- [Deployment](DEPLOYMENT.md) — Docker, FastAPI, AWS, GCP, monitoring
- [Main README](../README.md) — overview, quick start, full playlist roadmap
- [Projects](../PROJECTS.md) — the four bigger, multi-video projects
- [Contributing](../CONTRIBUTING.md) — how to contribute code or docs

## Module Documentation

Each module in the [playlist roadmap](../README.md#️-playlist-roadmap) maps to
a folder under `sessions/` where you can keep your own code-along notebooks:

| Module | Topic | Videos |
|--------|-------|--------|
| 0 | Introduction & Setup | 1–3 |
| 1 | Foundations of LangChain | 4–8 |
| 2 | Memory Systems | 9–13 |
| 3 | Retrieval-Augmented Generation (RAG) | 14–19 |
| 4 | RAG Advanced | 20–24 |
| 5 | LangChain Expression Language (LCEL) | 25–29 |
| 6 | Tools & Agents | 30–35 |
| 7 | Multi-Agent Systems | 36–40 |
| 8 | Production Deployment | 41–45 |

## API Reference

This repo ships a small `utils` package rather than a full library, so "API
reference" here means the docstrings on:

- [`utils/helpers.py`](../utils/helpers.py) — env, validation, text, I/O,
  logging, and decorator utilities
- [`app/main.py`](../app/main.py) — the minimal FastAPI service

For LangChain itself, the authoritative reference is the
[official LangChain documentation](https://python.langchain.com/).

## Tutorial Links

- ▶️ [Generative AI using LangChain — full playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) (CampusX)
- 🏫 [CampusX course bundle & notes](https://learnwith.campusx.in/products)

## FAQ

**Which LangChain version does this repo target?**
`langchain>=1.0.0` and the matching split packages (`langchain-core`,
`langchain-community`, `langchain-openai`, etc.) — see `requirements.txt`.

**Do I need an OpenAI key to follow along?**
The examples default to OpenAI's chat models for simplicity, but LangChain
is provider-agnostic — swap `ChatOpenAI` for another chat model integration
(e.g. Hugging Face, Anthropic) if you prefer.

**Can I use a different vector database instead of Chroma?**
Yes — swap the vector store in `examples/rag_demo.py`; LangChain exposes a
common interface across FAISS, Pinecone, Weaviate, and others.

**Why is my Chroma folder empty after running the RAG demo?**
Check that `--persist-dir` points somewhere writable and that the script
actually completed without raising — a missing/invalid API key stops
embedding generation before anything is persisted.

## Troubleshooting Guide

| Symptom | Likely Cause | Fix |
|---------|---------------|-----|
| `ModuleNotFoundError: No module named 'langchain_openai'` | Dependencies not installed | `pip install -r requirements.txt` |
| `AuthenticationError` from OpenAI | Missing/invalid `OPENAI_API_KEY` | Check `.env`, rerun `python -m utils.helpers` |
| `RateLimitError` | Too many requests / low quota | Add backoff (`utils.helpers.retry`), check provider dashboard |
| Docker `port already allocated` | Another process on 8000/8001 | Change the host port in `docker-compose.yml` |
| Notebook kernel doesn't see installed packages | Wrong kernel selected | `python -m ipykernel install --user --name=venv` |

## Glossary

- **LLM** — Large Language Model; the underlying text-generation model.
- **ChatModel** — A model interface built for message-based (chat) interaction.
- **Chain** — A sequence of calls (prompt → model → parser, etc.).
- **Runnable / LCEL** — LangChain's composable interface and the `|` syntax
  used to build pipelines from Runnables.
- **RAG** — Retrieval-Augmented Generation; grounding model output in
  retrieved documents.
- **Embedding** — A vector representation of text used for similarity search.
- **Vector Store** — A database optimized for storing and searching embeddings.
- **Retriever** — A component that fetches relevant chunks from a vector
  store (or other source) given a query.
- **Memory** — State that persists across turns of a conversation.
- **Tool** — A function an agent can call to take an action or fetch data.
- **Agent** — A component that decides which tools to call, and in what
  order, to complete a task.
