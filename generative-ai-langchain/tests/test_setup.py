"""
Environment, configuration, and utility function tests for the
Generative AI using LangChain course repo.

Run with:
    pytest tests/ -v

These tests deliberately avoid requiring real API keys or making live
network calls, so they run cleanly in CI.
"""

import importlib
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from utils.helpers import (  # noqa: E402
    chunk_text,
    clean_text,
    estimate_token_count,
    validate_api_key,
)


# --------------------------------------------------------------------------- #
# Environment configuration
# --------------------------------------------------------------------------- #
class TestEnvironmentConfiguration:
    def test_python_version(self):
        assert sys.version_info >= (3, 9), "This course requires Python 3.9+"

    def test_env_example_exists(self):
        assert (ROOT_DIR / ".env.example").exists(), ".env.example is missing"

    def test_requirements_file_exists(self):
        assert (ROOT_DIR / "requirements.txt").exists()

    def test_env_example_has_expected_keys(self):
        content = (ROOT_DIR / ".env.example").read_text(encoding="utf-8")
        for expected in ["OPENAI_API_KEY", "LANGCHAIN_API_KEY", "DATABASE_URL"]:
            assert expected in content, f"{expected} missing from .env.example"


# --------------------------------------------------------------------------- #
# API key validation
# --------------------------------------------------------------------------- #
class TestAPIKeyValidation:
    def test_valid_key_passes(self):
        assert validate_api_key("sk-" + "a" * 30, prefix="sk-") is True

    def test_empty_key_fails(self):
        assert validate_api_key("", prefix="sk-") is False
        assert validate_api_key(None, prefix="sk-") is False

    def test_placeholder_key_fails(self):
        assert validate_api_key("your_openai_api_key_here", prefix="sk-") is False

    def test_wrong_prefix_fails(self):
        assert validate_api_key("pk-" + "a" * 30, prefix="sk-") is False

    def test_too_short_fails(self):
        assert validate_api_key("sk-short", prefix="sk-", min_length=20) is False


# --------------------------------------------------------------------------- #
# Package imports
# --------------------------------------------------------------------------- #
class TestPackageImports:
    @pytest.mark.parametrize(
        "package",
        ["dotenv", "pandas", "requests", "fastapi", "pytest"],
    )
    def test_core_dependency_importable(self, package):
        importlib.import_module(package)

    @pytest.mark.parametrize(
        "package",
        [
            "langchain",
            "langchain_core",
            "langchain_openai",
            "langchain_community",
            "chromadb",
            "tiktoken",
        ],
    )
    def test_langchain_ecosystem_importable(self, package):
        pytest.importorskip(
            package, reason=f"{package} not installed in this environment"
        )


# --------------------------------------------------------------------------- #
# Utility functions
# --------------------------------------------------------------------------- #
class TestTextUtilities:
    def test_clean_text_collapses_whitespace(self):
        assert clean_text("  hello   world \n\n") == "hello world"

    def test_clean_text_handles_empty(self):
        assert clean_text("") == ""
        assert clean_text(None) == ""

    def test_chunk_text_short_text_returns_single_chunk(self):
        assert chunk_text("hello world", chunk_size=100) == ["hello world"]

    def test_chunk_text_splits_long_text(self):
        text = "a" * 2500
        chunks = chunk_text(text, chunk_size=1000, overlap=100)
        assert len(chunks) > 1
        assert all(len(c) <= 1000 for c in chunks)

    def test_chunk_text_rejects_bad_overlap(self):
        with pytest.raises(ValueError):
            chunk_text("hello", chunk_size=10, overlap=10)

    def test_estimate_token_count_is_positive(self):
        assert estimate_token_count("hello world") > 0
        assert estimate_token_count("") == 1  # floor of 1


# --------------------------------------------------------------------------- #
# "Database" connectivity (SQLite, matching DATABASE_URL default in .env.example)
# --------------------------------------------------------------------------- #
class TestDatabaseConnection:
    def test_sqlite_connection_works(self):
        """Simulates the DATABASE_URL default (sqlite:///./langchain.db)."""
        conn = sqlite3.connect(":memory:")
        try:
            cursor = conn.cursor()
            cursor.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, value TEXT)")
            cursor.execute("INSERT INTO test (value) VALUES (?)", ("ok",))
            conn.commit()
            cursor.execute("SELECT value FROM test WHERE id = 1")
            result = cursor.fetchone()
            assert result == ("ok",)
        finally:
            conn.close()
