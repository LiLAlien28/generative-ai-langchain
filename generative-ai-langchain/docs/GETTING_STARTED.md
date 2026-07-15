# 🚀 Getting Started

This guide walks you from a fresh clone to running your first LangChain
script.

## 1. Install Prerequisites

- Python 3.9+ (`python --version`)
- `git`
- An [OpenAI API key](https://platform.openai.com/api-keys)

## 2. Clone & Set Up

```bash
git clone https://github.com/yourusername/generative-ai-langchain.git
cd generative-ai-langchain

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## 3. Configure Environment Variables

```bash
cp .env.example .env
```

Open `.env` and fill in at least `OPENAI_API_KEY`. Everything else is
optional depending on which modules you're following.

Verify your setup:

```bash
python -m utils.helpers
```

You should see a checklist confirming which keys are configured.

## 4. Walk Through Your First Script

Open [`examples/basic_chain.py`](../examples/basic_chain.py) — it demonstrates
the three core LangChain building blocks chained together with LCEL:

```python
prompt = ChatPromptTemplate.from_messages([...])   # 1. format the input
model = ChatOpenAI(model="gpt-4o-mini")             # 2. call the LLM
parser = StrOutputParser()                          # 3. parse the output

chain = prompt | model | parser                     # compose with `|`
result = chain.invoke({"topic": "black holes", "style": "ELI5"})
```

Run it:

```bash
python examples/basic_chain.py --topic "quantum computing"
```

## 5. Common Operations

```bash
# Run the memory-enabled chatbot
python examples/chatbot.py

# Ask questions over a document (RAG)
python examples/rag_demo.py --file notes.txt --question "What's the summary?"

# Try the tool-calling agent
python examples/agent_demo.py --task "What is 12% of 850?"

# Run the test suite
make test

# Launch the welcome notebook
jupyter notebook notebooks/00_welcome.ipynb
```

## 6. Handling Errors

Every example fails gracefully with a clear message rather than a raw
traceback for the two most common issues:

```python
# Missing/placeholder API key
if not validate_api_key(os.getenv("OPENAI_API_KEY", ""), prefix="sk-"):
    logger.error("OPENAI_API_KEY is missing or malformed.")
    return 1
```

For transient errors (rate limits, timeouts), wrap calls with the `retry`
decorator from `utils/helpers.py`:

```python
from utils.helpers import retry

@retry(max_attempts=3, delay_seconds=2.0)
def call_model(chain, inputs):
    return chain.invoke(inputs)
```

## 7. Next Steps

- Work through the [Playlist Roadmap](../README.md#️-playlist-roadmap) module
  by module, keeping your own notebooks under `sessions/`.
- Try the four write-ups in [`PROJECTS.md`](../PROJECTS.md).
- When you reach Module 8, see [`DEPLOYMENT.md`](DEPLOYMENT.md) to containerize
  and ship what you've built.
- Questions or stuck? Check [`INDEX.md`](INDEX.md)'s FAQ / troubleshooting
  section, then open an issue using the templates in `.github/ISSUE_TEMPLATE/`.
