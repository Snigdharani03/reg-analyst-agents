# CLAUDE.md

Project rules for working in this repository.

## Environment
- Python 3.12, managed with **uv**.
- Add dependencies with `uv add <pkg>` (dev-only: `uv add --dev <pkg>`). Never use `pip`.

## Commands
- Tests: `uv run pytest`
- Lint: `uv run ruff check .`

## Secrets
- Never hard-code API keys or other secrets in code, tests, or docs.
- Never create, read, or edit `.env`. Document new variables in `.env.example` instead.

## Code style
- Type hints on all functions (parameters and return types).
- Docstrings on all public functions.

## LLM provider
- Keep the LLM provider configurable. Get models through `reg_analyst_agents.llm.get_llm()`,
  which reads `LLM_MODEL` (format `provider:model`) from settings. Do not import a
  provider-specific chat class elsewhere.

## Tests
- Write a pytest test (in `tests/`) for every new module.
- Tests must not need real API keys or make network calls.
