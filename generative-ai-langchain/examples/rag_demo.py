"""
Retrieval-Augmented Generation (RAG) Demo
===========================================
Loads a document, splits it into chunks, embeds and stores it in a Chroma
vector database, then answers questions using retrieved context — printing
the sources used alongside the answer.

Usage:
    python examples/rag_demo.py --file path/to/document.pdf --question "..."
    python examples/rag_demo.py --file path/to/notes.txt --question "..."
"""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.helpers import setup_logger, validate_api_key  # noqa: E402

logger = setup_logger(__name__)


def load_document(file_path: str):
    from langchain_community.document_loaders import PyPDFLoader, TextLoader

    suffix = Path(file_path).suffix.lower()
    if suffix == ".pdf":
        loader = PyPDFLoader(file_path)
    else:
        loader = TextLoader(file_path, encoding="utf-8")
    return loader.load()


def build_vectorstore(documents, persist_directory: str = "./chroma_db"):
    from langchain_chroma import Chroma
    from langchain_openai import OpenAIEmbeddings
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(documents)
    logger.info("Split document into %d chunks", len(chunks))

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectorstore = Chroma.from_documents(
        chunks, embeddings, persist_directory=persist_directory
    )
    return vectorstore


def build_rag_chain(vectorstore):
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.runnables import RunnableParallel, RunnablePassthrough
    from langchain_openai import ChatOpenAI

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    prompt = ChatPromptTemplate.from_template(
        "Answer the question using ONLY the context below. "
        "If the answer isn't in the context, say you don't know.\n\n"
        "Context:\n{context}\n\nQuestion: {question}"
    )
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    def format_docs(docs) -> str:
        return "\n\n".join(d.page_content for d in docs)

    rag_chain = (
        RunnableParallel(
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
        )
        | prompt
        | model
        | StrOutputParser()
    )
    return rag_chain, retriever


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a RAG demo over a document.")
    parser.add_argument("--file", required=True, help="Path to a .pdf or .txt file")
    parser.add_argument("--question", required=True, help="Question to ask")
    parser.add_argument(
        "--persist-dir", default="./chroma_db", help="Where to store the Chroma index"
    )
    args = parser.parse_args()

    load_dotenv()
    if not validate_api_key(os.getenv("OPENAI_API_KEY", ""), prefix="sk-"):
        logger.error("OPENAI_API_KEY is missing or malformed.")
        return 1

    if not Path(args.file).exists():
        logger.error("File not found: %s", args.file)
        return 1

    try:
        documents = load_document(args.file)
        vectorstore = build_vectorstore(documents, args.persist_dir)
        rag_chain, retriever = build_rag_chain(vectorstore)

        answer = rag_chain.invoke(args.question)
        sources = retriever.invoke(args.question)
    except Exception as exc:  # noqa: BLE001
        logger.error("RAG pipeline failed: %s", exc)
        return 1

    print("\n" + "=" * 60)
    print(f"Question: {args.question}")
    print("=" * 60)
    print(answer)
    print("\nSources:")
    for i, doc in enumerate(sources, start=1):
        page = doc.metadata.get("page", "n/a")
        src = doc.metadata.get("source", args.file)
        print(f"  [{i}] {src} (page {page})")
    print("=" * 60 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
