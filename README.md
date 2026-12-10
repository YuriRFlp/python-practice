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
