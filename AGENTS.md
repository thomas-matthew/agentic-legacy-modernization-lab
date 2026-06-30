# Repository Guidelines

## Project Structure & Module Organization

Source code lives in `src/modernization_lab/`. Synthetic legacy examples live in `examples/`, generated artifacts in `outputs/`, prompt templates in `prompts/`, evaluation material in `eval/`, and tests in `tests/`.

## Build, Test, and Development Commands

- `uv sync`: create the local environment.
- `uv run python -m pytest`: run analyzer tests.
- `PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch`: generate Markdown analysis.
- `PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch --json`: generate structured JSON.

## Coding Style & Naming Conventions

Use Python 3.11+ with 4-space indentation, type hints, and small pure functions. Use `snake_case` for modules, functions, and variables. Keep synthetic legacy filenames uppercase to mimic legacy platform naming.

## Testing Guidelines

Use pytest. Add tests before changing analyzer behavior. Test deterministic facts: component inventory, call graph edges, data access operations, business-rule extraction, and risk signals.

## Security & Content Safety

This repo is public. Never add private source code, customer data, proprietary prompts, internal architecture, or details from non-public systems. Keep examples synthetic and clearly labeled.
