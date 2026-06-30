# Agentic Legacy Modernization Lab

Synthetic, public-safe examples for AI-assisted legacy modernization workflows.

This repo demonstrates a small modernization loop:

1. Inventory legacy-style source files.
2. Extract call relationships, data access, business rules, and risk signals.
3. Generate reviewable Markdown and JSON artifacts.
4. Use prompt and evaluation templates to guide a human-in-the-loop documentation workflow.

All examples are synthetic. Do not add private product code, customer data, internal prompts, proprietary architecture, or non-public implementation details.

## Repository Layout

- `examples/claims_batch/` - synthetic Natural-like source files.
- `src/modernization_lab/` - deterministic analyzer and CLI.
- `outputs/claims_batch/` - generated Markdown and JSON examples.
- `prompts/` - public-safe prompt templates for analysis and review.
- `eval/` - evaluation rubric for generated documentation.
- `tests/` - pytest coverage for analyzer behavior.

## Quick Start

```bash
uv sync
uv run python -m pytest
PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch
PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch --json
```

Write generated artifacts to files:

```bash
PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch > outputs/claims_batch/analysis.md
PYTHONPATH=src uv run python -m modernization_lab examples/claims_batch --json > outputs/claims_batch/analysis.json
```

## What This Shows

- A deterministic extraction layer that produces stable facts from source files.
- A portfolio-safe model for agentic modernization workflows.
- Separation between source analysis, prompt-driven explanation, and evaluation.
- A public demonstration that avoids private IP while still showing real engineering judgment.

## Public-Safety Rules

- Use synthetic or public-domain source examples only.
- Keep prompts generic and reusable.
- Do not reference private repositories, private customers, internal systems, or employer-specific architecture.
- Review generated outputs before publishing.
