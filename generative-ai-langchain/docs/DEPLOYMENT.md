# 🚢 Deployment Guide

This guide covers taking the app from `app/main.py` (a minimal FastAPI
wrapper around a LangChain chain) to a running service — locally with
Docker, and in the cloud on AWS or GCP.

## 1. Local: Docker

```bash
cd docker
cp ../.env.example ../.env   # fill in your real keys first
docker compose up --build
```

This starts:
- **app** — the FastAPI service on `http://localhost:8000` (`/health`, `/chat`)
- **chromadb** — a persistent vector database on `http://localhost:8001`
- **monitoring** — a lightweight container log viewer on `http://localhost:9999`

Stop everything with `docker compose down` (add `-v` to also drop the Chroma
volume).

### Dockerfile Notes
- Based on `python:3.11-slim` for a small image.
- Installs dependencies before copying code, so rebuilds are fast when only
  application code changes.
- Runs as a non-root user and exposes a `/health` check.

## 2. FastAPI Deployment (Standalone)

For a single-process deployment without Docker:

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

Use multiple workers (`--workers`) or a process manager like `gunicorn` with
the `uvicorn.workers.UvicornWorker` class for production traffic:

```bash
gunicorn app.main:app -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:8000
```

## 3. AWS Deployment

**Option A — ECS Fargate (recommended for most teams)**
1. Build and push the image: `docker build -f docker/Dockerfile -t <ecr-repo-uri> . && docker push <ecr-repo-uri>`
2. Create an ECS Fargate service pointing at that image.
3. Store `OPENAI_API_KEY` and friends in **AWS Secrets Manager** and inject
   them as task-definition secrets — never bake keys into the image.
4. Put an Application Load Balancer in front for HTTPS termination and
   health checks against `/health`.

**Option B — EC2**
1. Provision an instance, install Docker, `git clone` this repo.
2. Run `docker compose up -d` from the `docker/` folder.
3. Put a reverse proxy (e.g. Nginx or an ALB) in front for TLS.

## 4. GCP Deployment (Cloud Run)

```bash
gcloud builds submit --tag gcr.io/<project-id>/langchain-course-app -f docker/Dockerfile .
gcloud run deploy langchain-course-app \
  --image gcr.io/<project-id>/langchain-course-app \
  --platform managed \
  --allow-unauthenticated=false \
  --set-secrets=OPENAI_API_KEY=openai-api-key:latest
```

Store secrets in **Secret Manager** and reference them with `--set-secrets`
rather than `--set-env-vars`.

## 5. Environment Configuration Checklist

| Variable | Required | Notes |
|----------|----------|-------|
| `OPENAI_API_KEY` | ✅ | Used by every example and `app/main.py` |
| `LANGCHAIN_API_KEY` / `LANGCHAIN_PROJECT` | Optional | Enables LangSmith tracing |
| `DATABASE_URL` | Optional | Defaults to local SQLite |
| `HUGGINGFACE_API_KEY` | Optional | Only needed for HF-hosted models/embeddings |

Never set real secrets via `--set-env-vars` / plain env files in production —
use your cloud provider's secret manager.

## 6. Performance Optimization

- **Stream responses** where possible (`chain.stream(...)`) to reduce
  perceived latency for chat endpoints.
- **Cache embeddings** for documents that don't change between requests.
- **Batch** embedding calls (`utils.helpers.batched`) instead of one-by-one.
- **Reuse the chain/model instance** (see `get_chain()` in `app/main.py`)
  instead of rebuilding it on every request.
- **Set a `k` limit** on retrievers (e.g. `search_kwargs={"k": 4}`) to bound
  latency and cost.

## 7. Monitoring Setup

- Enable **LangSmith** tracing by setting `LANGCHAIN_TRACING_V2=true` plus
  `LANGCHAIN_API_KEY` and `LANGCHAIN_PROJECT` in your environment — every
  chain/agent run becomes inspectable in the LangSmith UI.
- The bundled `monitoring` (Dozzle) service gives you a quick, no-setup view
  of container logs during local development — it is **not** meant to be
  exposed publicly as-is.
- For production-grade metrics, add a `/metrics` endpoint (e.g. with
  `prometheus-fastapi-instrumentator`) and scrape it with Prometheus +
  Grafana as a next step.
