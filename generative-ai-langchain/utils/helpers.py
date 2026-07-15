"""
Shared utility functions for the Generative AI using LangChain course repo.

Covers environment variable management, API key validation, lightweight
text processing, file I/O helpers, a timing decorator, a retry decorator,
and a pre-configured logger — used across notebooks, examples, and tests.
"""

from __future__ import annotations

import functools
import logging
import os
import re
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional, TypeVar

from dotenv import load_dotenv

T = TypeVar("T")


# --------------------------------------------------------------------------- #
# Exceptions
# --------------------------------------------------------------------------- #
class EnvironmentConfigError(Exception):
    """Raised when required environment configuration is missing or invalid."""


class MissingAPIKeyError(EnvironmentConfigError):
    """Raised when a required API key is missing."""


# --------------------------------------------------------------------------- #
# Logging
# --------------------------------------------------------------------------- #
def setup_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Create (or fetch) a logger with consistent formatting.

    Args:
        name: Usually ``__name__`` of the calling module.
        level: Logging level name, e.g. "DEBUG", "INFO", "WARNING".

    Returns:
        A configured ``logging.Logger`` instance.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:  # avoid duplicate handlers on repeated calls
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    return logger


_logger = setup_logger(__name__)


# --------------------------------------------------------------------------- #
# Environment variable management
# --------------------------------------------------------------------------- #
def load_environment(env_path: str = ".env") -> bool:
    """Load environment variables from a .env file if it exists.

    Args:
        env_path: Path to the .env file (relative to the current working
            directory by default).

    Returns:
        True if a .env file was found and loaded, False otherwise.
    """
    path = Path(env_path)
    if path.exists():
        load_dotenv(dotenv_path=path)
        _logger.info("Loaded environment variables from %s", path)
        return True
    _logger.warning(
        "No .env file found at %s — copy .env.example to .env first.", path
    )
    return False


def get_env_var(
    key: str, default: Optional[str] = None, required: bool = False
) -> Optional[str]:
    """Fetch an environment variable with an optional default and requirement check.

    Args:
        key: Environment variable name.
        default: Value to return if the variable is unset.
        required: If True, raise ``EnvironmentConfigError`` when missing.

    Returns:
        The variable's value, or ``default`` if unset and not required.
    """
    value = os.getenv(key, default)
    if required and not value:
        raise EnvironmentConfigError(
            f"Required environment variable '{key}' is not set."
        )
    return value


# --------------------------------------------------------------------------- #
# API key validation
# --------------------------------------------------------------------------- #
def validate_api_key(
    key: Optional[str], prefix: str = "sk-", min_length: int = 20
) -> bool:
    """Lightweight sanity check for an API key's shape (not a live check).

    Args:
        key: The API key string to validate.
        prefix: Expected prefix (OpenAI-style keys default to "sk-").
        min_length: Minimum acceptable length.

    Returns:
        True if the key looks well-formed, False otherwise.
    """
    if not key or not isinstance(key, str):
        return False
    if "your_" in key.lower() or key.lower().endswith("_here"):
        return False  # still the placeholder from .env.example
    if prefix and not key.startswith(prefix):
        return False
    return len(key) >= min_length


def check_environment() -> bool:
    """Print a human-readable summary of the current environment configuration.

    Used both interactively (notebooks) and as the ``langchain-course-check``
    console script defined in setup.py / pyproject.toml.

    Returns:
        True if the core required variable is present and well-formed.
    """
    load_environment()

    checks = {
        "OPENAI_API_KEY": validate_api_key(os.getenv("OPENAI_API_KEY"), prefix="sk-"),
        "HUGGINGFACE_API_KEY": bool(os.getenv("HUGGINGFACE_API_KEY")),
        "LANGCHAIN_API_KEY": bool(os.getenv("LANGCHAIN_API_KEY")),
    }

    print("Environment check:")
    for name, ok in checks.items():
        symbol = "✅" if ok else "⚠️ "
        print(f"  {symbol} {name}")

    required_ok = checks["OPENAI_API_KEY"]
    if not required_ok:
        print(
            "\n❌ OPENAI_API_KEY is missing or looks like a placeholder. "
            "Most examples in this repo will not run without it."
        )
    else:
        print("\n✅ Core setup looks good.")
    return required_ok


# --------------------------------------------------------------------------- #
# Text processing
# --------------------------------------------------------------------------- #
def clean_text(text: Optional[str]) -> str:
    """Collapse repeated whitespace and strip leading/trailing space."""
    return re.sub(r"\s+", " ", text or "").strip()


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list:
    """Split text into overlapping chunks using a simple sliding window.

    For production RAG pipelines prefer LangChain's
    ``RecursiveCharacterTextSplitter`` (see examples/rag_demo.py); this
    lightweight version is handy for quick scripts and tests.

    Args:
        text: The text to split.
        chunk_size: Maximum characters per chunk.
        overlap: Number of overlapping characters between consecutive chunks.

    Returns:
        A list of text chunks.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    text = text or ""
    if len(text) <= chunk_size:
        return [text] if text else []

    chunks = []
    start = 0
    step = chunk_size - overlap
    while start < len(text):
        chunks.append(text[start : start + chunk_size])
        start += step
    return chunks


def estimate_token_count(text: str) -> int:
    """Rough token estimate (~4 chars/token). Use `tiktoken` for exact counts."""
    return max(1, len(text or "") // 4)


# --------------------------------------------------------------------------- #
# File I/O helpers
# --------------------------------------------------------------------------- #
def ensure_dir(path) -> Path:
    """Create a directory (and parents) if it doesn't already exist."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def read_file(path, encoding: str = "utf-8") -> str:
    """Read and return the full contents of a text file."""
    return Path(path).read_text(encoding=encoding)


def write_file(path, content: str, encoding: str = "utf-8") -> Path:
    """Write text content to a file, creating parent directories if needed."""
    p = Path(path)
    ensure_dir(p.parent)
    p.write_text(content, encoding=encoding)
    return p


# --------------------------------------------------------------------------- #
# Decorators
# --------------------------------------------------------------------------- #
def timer(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator that logs how long a function took to run."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            _logger.info("%s took %.3fs", func.__name__, elapsed)

    return wrapper


def retry(
    max_attempts: int = 3, delay_seconds: float = 1.0, backoff: float = 2.0
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Decorator factory that retries a function on exception with backoff.

    Args:
        max_attempts: Total number of attempts before giving up.
        delay_seconds: Initial delay between attempts.
        backoff: Multiplier applied to the delay after each failed attempt.
    """

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            attempt, delay = 0, delay_seconds
            while True:
                attempt += 1
                try:
                    return func(*args, **kwargs)
                except Exception as exc:  # noqa: BLE001 - generic retry wrapper
                    if attempt >= max_attempts:
                        _logger.error(
                            "%s failed after %d attempts: %s",
                            func.__name__,
                            attempt,
                            exc,
                        )
                        raise
                    _logger.warning(
                        "%s failed (attempt %d/%d): %s — retrying in %.1fs",
                        func.__name__,
                        attempt,
                        max_attempts,
                        exc,
                        delay,
                    )
                    time.sleep(delay)
                    delay *= backoff

        return wrapper

    return decorator


# --------------------------------------------------------------------------- #
# Misc
# --------------------------------------------------------------------------- #
def safe_call(func: Callable[..., T], *args: Any, default: Any = None, **kwargs: Any) -> Any:
    """Call ``func`` and return ``default`` instead of raising on failure."""
    try:
        return func(*args, **kwargs)
    except Exception as exc:  # noqa: BLE001
        _logger.warning(
            "safe_call: %s raised %s", getattr(func, "__name__", func), exc
        )
        return default


def batched(iterable: Iterable[T], size: int) -> Iterator[list]:
    """Yield successive batches of ``size`` items from ``iterable``."""
    batch: list = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


if __name__ == "__main__":
    check_environment()
