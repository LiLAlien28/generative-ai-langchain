.PHONY: help setup test lint format clean build deploy

PYTHON := python3
PIP := pip

help:
	@echo "Available commands:"
	@echo "  make setup   - Create venv and install all dependencies"
	@echo "  make test    - Run the test suite with coverage"
	@echo "  make lint    - Run flake8 and mypy"
	@echo "  make format  - Format code with black and isort"
	@echo "  make clean   - Remove caches, build artifacts, and __pycache__"
	@echo "  make build   - Build the sdist and wheel distributions"
	@echo "  make deploy  - Upload the built package to PyPI"

setup:
	$(PYTHON) -m venv venv
	. venv/bin/activate && $(PIP) install --upgrade pip
	. venv/bin/activate && $(PIP) install -r requirements.txt
	. venv/bin/activate && pre-commit install
	@echo "✅ Environment ready. Activate it with: source venv/bin/activate"

test:
	pytest tests/ -v --cov=utils --cov=app --cov-report=term-missing

lint:
	flake8 utils app examples tests
	mypy utils app --ignore-missing-imports

format:
	black utils app examples tests
	isort utils app examples tests

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build dist .pytest_cache .mypy_cache .coverage htmlcov chroma_db

build: clean
	$(PYTHON) -m pip install --upgrade build
	$(PYTHON) -m build

deploy: build
	$(PYTHON) -m pip install --upgrade twine
	twine upload dist/*
