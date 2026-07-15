"""
Basic LangChain Chain Example
==============================
Demonstrates the core LangChain building blocks using LCEL (LangChain
Expression Language): a prompt template piped into a chat model piped
into an output parser.

Usage:
    python examples/basic_chain.py --topic "black holes"
    python examples/basic_chain.py --topic "the French Revolution" --style eli5

Requires OPENAI_API_KEY to be set (see .env.example).
"""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Make the repo root importable so `utils` resolves when run directly.
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.helpers import setup_logger, validate_api_key  # noqa: E402

logger = setup_logger(__name__)


def build_chain():
    """Construct a simple LCEL chain: prompt -> model -> parser."""
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_openai import ChatOpenAI

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a friendly teacher who explains topics clearly. "
                "Adapt your explanation to the requested style.",
            ),
            ("human", "Explain '{topic}' in the style of: {style}"),
        ]
    )
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.4)
    parser = StrOutputParser()

    # The `|` operator composes Runnables into a single pipeline.
    return prompt | model | parser


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a basic LangChain LCEL chain.")
    parser.add_argument("--topic", required=True, help="Topic to explain")
    parser.add_argument(
        "--style",
        default="a simple, everyday explanation (ELI5)",
        help="Explanation style, e.g. 'ELI5', 'a pirate', 'a college lecture'",
    )
    args = parser.parse_args()

    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not validate_api_key(api_key, prefix="sk-"):
        logger.error(
            "OPENAI_API_KEY is missing or malformed. Copy .env.example to .env "
            "and add a valid key before running this example."
        )
        return 1

    try:
        chain = build_chain()
        result = chain.invoke({"topic": args.topic, "style": args.style})
    except Exception as exc:  # noqa: BLE001 - top-level example, keep it simple
        logger.error("Chain execution failed: %s", exc)
        return 1

    print("\n" + "=" * 60)
    print(f"Topic: {args.topic}")
    print("=" * 60)
    print(result)
    print("=" * 60 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
