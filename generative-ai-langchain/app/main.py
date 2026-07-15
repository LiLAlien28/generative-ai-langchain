"""
Minimal FastAPI service wrapping a basic LangChain chain.

This is the entry point referenced by docker/Dockerfile and
docker/docker-compose.yml (Module 8: Production Deployment, Video 41).

Run locally:
    uvicorn app.main:app --reload

Endpoints:
    GET  /health   - liveness check
    POST /chat     - {"message": "..."} -> {"response": "..."}
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

load_dotenv()

app = FastAPI(
    title="Generative AI using LangChain — Demo API",
    description="A minimal FastAPI wrapper around a LangChain chain.",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


def _build_chain():
    """Build the LCEL chain lazily so the app can start without an API key."""
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_openai import ChatOpenAI

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant."),
            ("human", "{message}"),
        ]
    )
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)
    return prompt | model | StrOutputParser()


_chain = None


def get_chain():
    """Return a cached chain instance, building it on first use."""
    global _chain
    if _chain is None:
        _chain = _build_chain()
    return _chain


@app.get("/health")
def health() -> dict:
    """Liveness check used by the Dockerfile HEALTHCHECK and load balancers."""
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    """Send a message to the chain and return its response."""
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(
            status_code=500, detail="OPENAI_API_KEY is not configured"
        )
    try:
        result = get_chain().invoke({"message": payload.message})
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return ChatResponse(response=result)
