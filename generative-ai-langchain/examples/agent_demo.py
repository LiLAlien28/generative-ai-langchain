"""
Agent Demo — Tools + LangChain 1.0 create_agent
==================================================
Defines two simple tools (a safe calculator and a text-analysis tool) and
wires them to an agent built with `langchain.agents.create_agent` — the
LangChain 1.0 (GA Oct 2025) way of building tool-using agents on top of
LangGraph's runtime.

If you're on a pre-1.0 LangChain install, use
`langgraph.prebuilt.create_react_agent` or the legacy `AgentExecutor` /
`create_tool_calling_agent` from `langchain-classic` instead — the tool
definitions below work unchanged either way.

Usage:
    python examples/agent_demo.py --task "What is 15% of 240, and how many words is 'LangChain is fun'?"
"""

import argparse
import ast
import operator
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.helpers import setup_logger, validate_api_key  # noqa: E402

logger = setup_logger(__name__)

# --------------------------------------------------------------------------- #
# Safe arithmetic evaluator (deliberately does NOT use eval()/exec())
# --------------------------------------------------------------------------- #
_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Mod: operator.mod,
}


def _safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](
            _safe_eval(node.left), _safe_eval(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Unsupported or unsafe expression")


def safe_calculate(expression: str) -> float:
    """Evaluate a basic arithmetic expression without using eval()."""
    tree = ast.parse(expression, mode="eval")
    return _safe_eval(tree.body)


def build_tools():
    from langchain_core.tools import tool

    @tool
    def calculator(expression: str) -> str:
        """Evaluate a basic arithmetic expression, e.g. '15 * 0.20' or '(3 + 4) / 2'."""
        try:
            return str(safe_calculate(expression))
        except Exception as exc:  # noqa: BLE001
            return f"Could not evaluate '{expression}': {exc}"

    @tool
    def text_stats(text: str) -> str:
        """Return the word count and character count of a piece of text."""
        words = len(text.split())
        chars = len(text)
        return f"{words} words, {chars} characters"

    return [calculator, text_stats]


def build_agent():
    from langchain.agents import create_agent
    from langchain_openai import ChatOpenAI

    tools = build_tools()
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    system_prompt = (
        "You are a helpful assistant with access to tools. Use them whenever "
        "they would give a more accurate answer than reasoning alone."
    )
    return create_agent(model=model, tools=tools, prompt=system_prompt)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the tool-calling agent demo.")
    parser.add_argument("--task", required=True, help="Task/question for the agent")
    args = parser.parse_args()

    load_dotenv()
    if not validate_api_key(os.getenv("OPENAI_API_KEY", ""), prefix="sk-"):
        logger.error("OPENAI_API_KEY is missing or malformed.")
        return 1

    try:
        agent = build_agent()
        result = agent.invoke({"messages": [{"role": "user", "content": args.task}]})
        final_message = result["messages"][-1]
        output = final_message.content
    except Exception as exc:  # noqa: BLE001
        logger.error("Agent execution failed: %s", exc)
        return 1

    print("\n" + "=" * 60)
    print(f"Task: {args.task}")
    print("=" * 60)
    print(output)
    print("=" * 60 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
