# djangoproject

A lightweight Django test scaffold that demonstrates a minimal repository setup for running Django-based unit tests.

## Overview

This repository is intentionally small and focuses on a clean testing setup:

- a minimal Django settings module for test execution
- a basic Django `TestCase` smoke test
- standard Python packaging metadata for the project

## Project Structure

- `tests/settings.py` — Django settings used by the test environment
- `tests/test_basic.py` — a simple smoke test proving the basic Django test harness works
- `requirements.txt` — runtime dependencies
- `pyproject.toml` — package metadata for the project

## Requirements

- Python 3.8+
- pip

## Getting Started

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

You can run the repository tests with the built-in unittest discovery command:

```bash
python -m unittest discover -s tests -v
```

## CI with GitHub Actions

This repository includes a GitHub Actions workflow at [.github/workflows/django.yml](.github/workflows/django.yml) that automatically runs the Django test suite on every push or pull request to the `main` branch.

The workflow:

- checks out the repository
- sets up Python 3.11
- installs dependencies from `requirements.txt`
- runs the Django test suite using:

```bash
python -m django test
```

## Notes

- The current test suite is intentionally minimal and meant to validate the environment and test wiring.
- The sample Django settings are configured for an in-memory SQLite database and a lightweight test-only setup.
