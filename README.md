# Python Practice

My Python practice repository while I move from frontend into AI engineering.
Small scripts written with modern tooling.

## Tooling
- [uv](https://docs.astral.sh/uv/) for Python versions, environments and dependencies
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting

## Run
```bash
uv sync
uv run scripts/<folder>/main.py
```

## Contents
| Folder | What it does | Concepts |
|---|---|---|
| `scripts/expense-tracker` | Reads expenses from a JSON file, validates them and prints a report with totals by category and the biggest expense | files, JSON, dicts, functions, type hints, data validation, error handling, f-string formatting |
| `scripts/files-organizer` | Copies the files in `sandbox/` into category folders inside `production/` (images, documents, videos and so on), without overwriting files that have the same name | pathlib, shutil, classes, dataclasses, `Counter`, custom exceptions, type hints |
| `scripts/github-report` | Fetches a user's public repositories from the GitHub API, keeps only selected fields and saves them to `reports/repos.json` | HTTP requests with `requests`, JSON, dict comprehensions, error handling, pathlib, type hints |
