"""Setup configuration for the Generative AI using LangChain course repository."""

from pathlib import Path

from setuptools import find_packages, setup

ROOT_DIR = Path(__file__).resolve().parent
LONG_DESCRIPTION = (ROOT_DIR / "README.md").read_text(encoding="utf-8")


def parse_requirements(filename: str) -> list:
    """Read a requirements file and return a clean list of package specs."""
    requirements_path = ROOT_DIR / filename
    requirements = []
    for line in requirements_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            requirements.append(line)
    return requirements


setup(
    name="generative-ai-langchain",
    version="0.1.0",
    description=(
        "Hands-on notes, examples, and utilities for the "
        "'Generative AI using LangChain' course."
    ),
    long_description=LONG_DESCRIPTION,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/generative-ai-langchain",
    license="MIT",
    packages=find_packages(include=["utils", "utils.*", "app", "app.*"]),
    include_package_data=True,
    python_requires=">=3.9",
    install_requires=parse_requirements("requirements.txt"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    entry_points={
        "console_scripts": [
            "langchain-course-check=utils.helpers:check_environment",
        ],
    },
    project_urls={
        "Course Playlist": "https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0",
        "Documentation": "https://github.com/yourusername/generative-ai-langchain/blob/main/docs/INDEX.md",
        "Issue Tracker": "https://github.com/yourusername/generative-ai-langchain/issues",
    },
)
