# Project: ubisunt

ubisunt: A small CLI that answers three questions about the developer tools on your machine: **what is installed, which version, and where does it live?**

## Stack & Commands
- Python CLI managed with `uv` (see `.python-version` and `pyproject.toml`).
- Tests: `uv run pytest`
- Lint & format: `uv run ruff check` / `uv run ruff format`
- Type check: `uv run mypy src`

## Project Layout
- `src/ubisunt/` — main package code
- `tests/` — pytest test suite
- `config.example.toml` — sample config (real user config lives in `~/.config/ubisunt/`, never in the repo)

## Project Constraints
- Keep test fixtures and examples generic—never use personal machine paths or real config data.
