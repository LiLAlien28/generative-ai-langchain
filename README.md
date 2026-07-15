<div align="center">

# 🚀 Generative AI using LangChain

### Hands-on notes, code-alongs, and projects for building LLM apps with LangChain — from your first chain to a production deployment.

[![LangChain](https://img.shields.io/badge/LangChain-1.0+-1C3C3C?style=for-the-badge)](https://python.langchain.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/yourusername/generative-ai-langchain?style=for-the-badge&color=brightgreen)](https://github.com/yourusername/generative-ai-langchain/stargazers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=for-the-badge)](CONTRIBUTING.md)

**[▶️ Watch the Playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)** • **[📖 Docs](docs/INDEX.md)** • **[🚀 Quick Start](#-quick-start)** • **[🧩 Projects](#-projects)** • **[🤝 Contributing](CONTRIBUTING.md)**

</div>

---

## 📺 About This Repository

This repo is my personal companion to the **[Generative AI using LangChain](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)** playlist by **[CampusX](https://learnwith.campusx.in/)**. It mirrors the same module/video structure as the course so I have one organized place for runnable examples, notebooks, and my own notes while working through it. Full credit for the curriculum and teaching goes to CampusX — if you want the actual lessons, watch the playlist or check out their [course bundle](https://learnwith.campusx.in/products).

Everything in this repo (code, examples, docs) is my own implementation written while following along — not CampusX's course material itself.

---

## 📑 Table of Contents

- [About This Repository](#-about-this-repository)
- [What You'll Learn](#-what-youll-learn)
- [Prerequisites](#-prerequisites)
- [Quick Start](#-quick-start)
- [Folder Structure](#-folder-structure)
- [Playlist Roadmap](#️-playlist-roadmap)
- [Projects](#-projects)
- [Technologies Used](#️-technologies-used)
- [Documentation](#-documentation)
- [Contributing](#-contributing)
- [License](#-license)
- [Support This Repo](#-support-this-repo)

---

## ✅ What You'll Learn

- [x] Core LangChain building blocks — LLMs, ChatModels, prompts, and chains
- [x] Memory systems for conversational AI (buffer, window, summary, vector, entity)
- [x] Retrieval-Augmented Generation (RAG) — from basic to advanced (re-ranking, citations, evaluation)
- [x] LangChain Expression Language (LCEL) — composition, parallelism, streaming
- [x] Tools & agents — ReAct-style reasoning, tool-calling, SQL agents, toolkits
- [x] Multi-agent systems — agent teams, supervisors, communication patterns
- [x] Production deployment — FastAPI, Docker, vector DB hosting, monitoring

## 📋 Prerequisites

- Python 3.9 or higher
- Basic Python programming knowledge
- An [OpenAI API key](https://platform.openai.com/api-keys) (or another supported LLM provider)
- (Optional) A [LangSmith](https://smith.langchain.com/) account for tracing
- Familiarity with the command line and `git`

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/generative-ai-langchain.git
cd generative-ai-langchain

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# then edit .env and add your own API keys

# 5. Verify your setup
python -m utils.helpers

# 6. Launch the welcome notebook
jupyter notebook notebooks/00_welcome.ipynb
```

Prefer one container instead? See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for the Docker workflow (`cd docker && docker compose up --build`).

## 📁 Folder Structure

```
generative-ai-langchain/
├── .github/
│   ├── workflows/            # CI and release pipelines
│   ├── ISSUE_TEMPLATE/       # Bug report & feature request templates
│   └── PULL_REQUEST_TEMPLATE.md
├── app/
│   └── main.py                # Minimal FastAPI service (Module 8)
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── docs/
│   ├── INDEX.md
│   ├── GETTING_STARTED.md
│   └── DEPLOYMENT.md
├── examples/
│   ├── basic_chain.py         # LCEL fundamentals
│   ├── chatbot.py             # Memory-enabled chatbot
│   ├── rag_demo.py            # Retrieval-augmented generation
│   └── agent_demo.py          # Tool-calling agent
├── notebooks/
│   └── 00_welcome.ipynb
├── projects/                  # Bigger, multi-video projects (see PROJECTS.md)
├── sessions/                  # Your own per-video code-along notes go here
├── tests/
│   └── test_setup.py
├── utils/
│   └── helpers.py
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── Makefile
├── PROJECTS.md
├── README.md
├── requirements.txt
├── SECURITY.md
├── setup.cfg
├── setup.py
└── pyproject.toml
```

## 🗺️ Playlist Roadmap

This table mirrors the [playlist's](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) video order so it's easy to jump between a video and the matching code here. Fork this repo and check items off as you complete them.

### Module 0 — Introduction & Setup
| # | Topic | Key Concepts |
|---|-------|--------------|
| 1 | What is LangChain? | Framework overview, why it matters for LLM apps |
| 2 | Setup & Environment | Python env, API keys, installation |
| 3 | Curriculum Roadmap | Full learning path & timeline |

### Module 1 — Foundations of LangChain
| # | Topic | Key Concepts |
|---|-------|--------------|
| 4 | LLMs vs ChatModels | OpenAI, Hugging Face, Anthropic model types |
| 5 | Prompt Templates | Dynamic prompts, variables, few-shot examples |
| 6 | Chains — The Core Concept | Simple, sequential, and custom chains |
| 7 | LLM Chain Deep Dive | Combining LLMs and prompts into workflows |
| 8 | Runnables in LangChain | The Runnable interface & composition |

### Module 2 — Memory Systems
| # | Topic | Key Concepts |
|---|-------|--------------|
| 9 | Introduction to Memory | Why memory matters in conversational AI |
| 10 | Conversation Memory | Buffer memory, history management |
| 11 | Window & Summary Memory | Windowed and summarized history |
| 12 | Vector Memory | Long-term memory via vector retrieval |
| 13 | Entity Memory | Entity recognition & tracking |

### Module 3 — Retrieval-Augmented Generation (RAG)
| # | Topic | Key Concepts |
|---|-------|--------------|
| 14 | What is RAG? | Architecture & use cases |
| 15 | Document Loading | PDFs, CSVs, websites, transcripts |
| 16 | Text Splitting | Recursive / semantic chunking strategies |
| 17 | Embeddings | OpenAI & Hugging Face embeddings |
| 18 | Vector Databases | ChromaDB setup & integration |
| 19 | Retrieval Chains | RetrievalQA and friends |

### Module 4 — RAG Advanced
| # | Topic | Key Concepts |
|---|-------|--------------|
| 20 | Advanced Retrieval | ParentDocumentRetriever, MultiQueryRetriever |
| 21 | Re-ranking & Filtering | Improving retrieval quality |
| 22 | RAG with Source Citations | Citing sources in responses |
| 23 | Conversational RAG | RAG combined with memory |
| 24 | RAG Evaluation | Metrics & evaluation frameworks |

### Module 5 — LangChain Expression Language (LCEL)
| # | Topic | Key Concepts |
|---|-------|--------------|
| 25 | Introduction to LCEL | Why LCEL, core principles |
| 26 | Composing Chains with LCEL | Pipe syntax, RunnableSequence |
| 27 | Parallel Execution | RunnableParallel |
| 28 | Custom Runnables | Building your own runnable functions |
| 29 | Streaming & Batch | Streaming and batch processing |

### Module 6 — Tools & Agents
| # | Topic | Key Concepts |
|---|-------|--------------|
| 30 | What are Agents? | Agent architecture basics |
| 31 | Creating Tools | Function, custom, and API tools |
| 32 | Agent Types | ReAct, conversational, tool-calling, structured chat |
| 33 | ReAct Agent | Reasoning + acting implementation |
| 34 | SQL Agent | Natural language to SQL |
| 35 | Toolkits | Pre-built toolkits (Zapier, Search, Wikipedia) |

### Module 7 — Multi-Agent Systems
| # | Topic | Key Concepts |
|---|-------|--------------|
| 36 | Introduction to Multi-Agent | When to use multiple agents |
| 37 | Agent Teams | Specialized-role agent teams |
| 38 | Agent Communication | How agents collaborate |
| 39 | Agent with Supervisor | Hierarchical agent systems |
| 40 | Multi-Agent Workflows | Sequential, parallel, conditional |

### Module 8 — Production Deployment
| # | Topic | Key Concepts |
|---|-------|--------------|
| 41 | FastAPI Integration | REST APIs for LangChain apps |
| 42 | Deploying Vector Databases | Hosting ChromaDB |
| 43 | Authentication & Sessions | User sessions, API key management |
| 44 | Monitoring & Logging | LangSmith integration & tracing |
| 45 | Docker Deployment | Containerizing LangChain apps |

## 🧩 Projects

| Project | Description | Videos | Folder |
|---------|-------------|--------|--------|
| 🤖 Chatbot with Memory | Conversational AI that remembers context | 9–13 | [`examples/chatbot.py`](examples/chatbot.py) |
| 📄 Document Q&A | RAG system over PDFs/CSVs | 14–19 | [`examples/rag_demo.py`](examples/rag_demo.py) |
| 📚 Knowledge Assistant | Advanced RAG with citations & re-ranking | 20–24 | `projects/` |
| 🕸️ Multi-Agent System | A team of specialized, collaborating agents | 36–40 | `projects/` |

Full write-ups (features, stretch goals) live in [`PROJECTS.md`](PROJECTS.md).

## 🛠️ Technologies Used

<p>
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square" alt="LangChain"/>
<img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI"/>
<img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"/>
<img src="https://img.shields.io/badge/ChromaDB-FF6F00?style=flat-square" alt="ChromaDB"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/>
<img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter"/>
<img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/>
</p>

## 📖 Documentation

- [`docs/INDEX.md`](docs/INDEX.md) — full docs navigation, FAQ, glossary
- [`docs/GETTING_STARTED.md`](docs/GETTING_STARTED.md) — step-by-step setup walkthrough
- [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) — Docker, FastAPI, AWS & GCP deployment
- [Official LangChain Docs](https://python.langchain.com/)

## 🤝 Contributing

Contributions, corrections, and extra examples are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and our [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) before opening a PR.

## 📄 License

The code in this repository is licensed under the [MIT License](LICENSE). The course curriculum and video content belong to CampusX — this license covers the code here only, not their material.

## ⭐ Support This Repo

If this helped organize your own learning, consider starring ⭐ and forking it to track your own progress — and don't forget to check out the [original playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) and [CampusX](https://learnwith.campusx.in/) itself.

<div align="center">
<sub>Built while learning from CampusX's Generative AI using LangChain course.</sub>
</div>
