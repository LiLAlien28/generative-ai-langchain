# Contributing to Generative AI using LangChain

First off, thanks for taking the time to contribute! 🎉 This repository is a
learning companion to CampusX's *Generative AI using LangChain* playlist, so
contributions that fix bugs, improve examples, add tests, or clarify docs are
all very welcome.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Code Style Guidelines](#code-style-guidelines)
- [Testing Requirements](#testing-requirements)
- [Commit Message Convention](#commit-message-convention)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting Guidelines](#issue-reporting-guidelines)
- [Local Development Workflow](#local-development-workflow)

## Code of Conduct

This project follows our [Code of Conduct](CODE_OF_CONDUCT.md). By
participating, you're expected to uphold it.

## Getting Started

1. Fork the repository and clone your fork locally.
2. Look through [open issues](../../issues) for something to work on, or open
   a new one to discuss your idea before writing code.
3. Create a feature branch off `main`.

## Development Setup

```bash
# Clone your fork
git clone https://github.com/<your-username>/generative-ai-langchain.git
cd generative-ai-langchain

# Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install runtime + dev dependencies
pip install -r requirements.txt
pip install -e .

# Install git hooks
pre-commit install

# Configure environment variables
cp .env.example .env
# add your own API keys to .env — never commit this file
```

Or simply run `make setup`.

## Code Style Guidelines

- Follow [PEP 8](https://peps.python.org/pep-0008/).
- Format code with **black** (`make format`) — line length 88.
- Sort imports with **isort** (black-compatible profile).
- Lint with **flake8** and type-check with **mypy** (`make lint`).
- Prefer clear, descriptive names over comments explaining unclear ones.
- Add docstrings to public functions, classes, and modules (Google style).
- Keep functions focused; extract shared logic into `utils/helpers.py`.

## Testing Requirements

- All new functionality should include tests in `tests/`.
- Run the suite locally before opening a PR: `make test` (or `pytest tests/ -v`).
- Tests must not require real API keys — mock external calls, or test the
  offline logic (validation, parsing, chunking, etc.) instead.
- Aim to keep or improve overall coverage; don't remove tests to make CI pass.

## Commit Message Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short summary>

[optional body]
[optional footer(s)]
```

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`.

Examples:
```
feat(rag): add source citation formatting to rag_demo.py
fix(chatbot): handle empty input without crashing
docs(readme): clarify quick start steps
```

## Pull Request Process

1. Ensure `make lint` and `make test` pass locally.
2. Update relevant documentation (README, docs/, docstrings) for any behavior
   change.
3. Fill out the [PR template](.github/PULL_REQUEST_TEMPLATE.md) completely.
4. Link the issue your PR addresses, if any (`Fixes #123`).
5. A maintainer will review your PR — please respond to feedback promptly.
6. Once approved and CI is green, a maintainer will merge your PR.

## Issue Reporting Guidelines

- Search existing issues before opening a new one.
- Use the [bug report](.github/ISSUE_TEMPLATE/bug_report.md) or
  [feature request](.github/ISSUE_TEMPLATE/feature_request.md) template.
- Include your Python version, OS, and the exact error/traceback for bugs.
- One issue per topic keeps discussion focused and easy to track.

## Local Development Workflow

```bash
make setup     # install deps + pre-commit hooks
make format    # auto-format with black + isort
make lint      # flake8 + mypy
make test      # run pytest with coverage
make clean     # remove caches / build artifacts
```

Thanks again for contributing — see you in the PRs! 🚀
