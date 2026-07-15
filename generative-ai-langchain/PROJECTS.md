# 🧩 Projects

Bigger, multi-video builds that combine several modules into one project.
Each links back to the videos it draws on in the
[Playlist Roadmap](README.md#️-playlist-roadmap).

---

## 1. 🤖 Chatbot with Memory
**Videos:** 9–13 (Module 2 — Memory Systems)
**Starter code:** [`examples/chatbot.py`](examples/chatbot.py)

A command-line conversational assistant that remembers prior turns within a
session.

**Features**
- Session-based message history (`RunnableWithMessageHistory`)
- `/reset` and `/history` commands for inspecting and clearing memory
- Swappable memory strategy (buffer today; try window/summary memory as a
  stretch goal using the concepts from videos 10–11)

**Stretch goals:** persist history to SQLite (see `DATABASE_URL` in
`.env.example`) so memory survives a restart; add entity memory (video 13) to
track named people/places across the conversation.

---

## 2. 📄 Document Q&A System
**Videos:** 14–19 (Module 3 — RAG)
**Starter code:** [`examples/rag_demo.py`](examples/rag_demo.py)

Answer questions grounded in your own PDFs/text files using
retrieval-augmented generation.

**Features**
- Document loading (PDF/TXT), recursive chunking, OpenAI embeddings
- Chroma vector store with local persistence
- LCEL retrieval chain that returns an answer *and* its sources

**Stretch goals:** add CSV/website loaders (video 15); experiment with chunk
size/overlap and measure the effect on answer quality (videos 16–17).

---

## 3. 📚 Knowledge Assistant (Advanced RAG)
**Videos:** 20–24 (Module 4 — RAG Advanced)
**Suggested location:** `projects/knowledge_assistant/`

An upgraded version of the Document Q&A system with better retrieval quality
and answer trustworthiness.

**Features to build**
- Swap the retriever for a `MultiQueryRetriever` or `ParentDocumentRetriever`
  (video 20)
- Add a re-ranking step to improve precision on top-k results (video 21)
- Format inline source citations in the final answer (video 22, similar to
  the citation printing already in `rag_demo.py`)
- Wrap the whole thing with conversational memory (video 23)
- Add a small evaluation harness — even 10–15 labeled Q/A pairs — to track
  answer quality as you tune the pipeline (video 24)

---

## 4. 🕸️ Multi-Agent System
**Videos:** 36–40 (Module 7 — Multi-Agent Systems)
**Suggested location:** `projects/multi_agent_system/`

A small team of specialized agents that collaborate on a task, extending the
single-agent pattern in [`examples/agent_demo.py`](examples/agent_demo.py).

**Features to build**
- Two or three agents with distinct roles and tool access (e.g. a
  "researcher" agent and a "writer" agent)
- A supervisor agent that routes work between them (video 39)
- A defined communication protocol / shared state between agents (video 38)
- At least one workflow variant beyond pure sequential (parallel or
  conditional routing — video 40)

---

Have an idea for a fifth project (e.g. the SQL Agent from video 34)? Open an
issue using the
[feature request template](.github/ISSUE_TEMPLATE/feature_request.md) — PRs
that add a fully working project are very welcome.
