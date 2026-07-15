"""
Memory-Enabled Chatbot Example
================================
A command-line chatbot that remembers the conversation history for the
duration of the session, built with LangChain's RunnableWithMessageHistory
(langchain_core) combined with ChatMessageHistory (langchain_community).

Usage:
    python examples/chatbot.py

Commands inside the chat:
    /reset    - clear the conversation history
    /history  - print the raw message history
    /exit     - quit
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.helpers import setup_logger, validate_api_key  # noqa: E402

logger = setup_logger(__name__)

SESSION_ID = "cli-session"


def build_chatbot():
    from langchain_community.chat_message_histories import ChatMessageHistory
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_core.runnables.history import RunnableWithMessageHistory
    from langchain_openai import ChatOpenAI

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful, concise assistant."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}"),
        ]
    )
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.6)
    chain = prompt | model

    store = {}

    def get_history(session_id: str):
        if session_id not in store:
            store[session_id] = ChatMessageHistory()
        return store[session_id]

    chatbot = RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="input",
        history_messages_key="history",
    )
    return chatbot, store


def main() -> int:
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not validate_api_key(api_key, prefix="sk-"):
        logger.error(
            "OPENAI_API_KEY is missing or malformed. Copy .env.example to .env "
            "and add a valid key before running this example."
        )
        return 1

    chatbot, store = build_chatbot()
    config = {"configurable": {"session_id": SESSION_ID}}

    print("LangChain Course Chatbot — type /exit to quit, /reset to clear memory.\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return 0

        if not user_input:
            continue
        if user_input.lower() == "/exit":
            print("Goodbye!")
            return 0
        if user_input.lower() == "/reset":
            store.pop(SESSION_ID, None)
            print("(memory cleared)\n")
            continue
        if user_input.lower() == "/history":
            history = store.get(SESSION_ID)
            if not history or not history.messages:
                print("(no messages yet)\n")
            else:
                for msg in history.messages:
                    print(f"  [{msg.type}] {msg.content}")
            continue

        try:
            response = chatbot.invoke({"input": user_input}, config=config)
            print(f"Bot: {response.content}\n")
        except Exception as exc:  # noqa: BLE001
            logger.error("Chat turn failed: %s", exc)
            print("Sorry, something went wrong. Check the logs.\n")


if __name__ == "__main__":
    raise SystemExit(main())
