# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Run dev server
uvicorn app.main:app --reload

# Run all tests
python3 -m pytest

# Run a single test file
python3 -m pytest tests/test_tasks.py

# Run a single test by name
python3 -m pytest tests/test_tasks.py::test_create_task

# Check for syntax errors
python3 -m compileall app tests
```

No lint or type-check tooling is configured (no Ruff, Black, or mypy). Do not assume or add them unless explicitly requested.

## Architecture

This is a FastAPI MVP backed entirely by an in-memory store — there is no database.

**Request flow:** HTTP request → middleware (`X-Request-ID`, `X-Process-Time` headers) → route handler (thin) → dependency injection (`app/api/deps.py`) → service (`app/services/`) → response schema

Key wiring points:

- `app/main.py` — creates the FastAPI app, registers middleware, installs the not-found exception handler, mounts the API router at `/api/v1`, and stores `TaskService` at `app.state.task_service` during lifespan startup.
- `app/api/deps.py` — provides the shared auth dependency (validates `Authorization: Bearer <token>`) and injects `TaskService` from `app.state`. Always reuse these; never re-implement them in route files.
- `app/core/config.py` — all env vars as a `Settings` object backed by `pydantic-settings`. `DEMO_TOKEN` defaults to `demo-token`. Copy `.env.example` to `.env` for local overrides.
- `app/exceptions.py` — defines `ResourceNotFoundError`; `main.py` installs the handler that returns a JSON 404 with `detail` and `request_id` fields.
- `app/services/task_service.py` — all task business logic and in-memory state. When `SEED_DEMO_DATA=true`, demo tasks are seeded at startup for the demo user.

**Adding a new resource** — follow this order:
1. Add schemas in `app/schemas/`
2. Add service logic in `app/services/`
3. Add a route module in `app/api/routes/`
4. Register it in `app/api/router.py`
5. Add tests in `tests/`
6. Update `README.md` if the external API contract changes

## Conventions

- Route handlers stay thin — business logic belongs in `app/services/`, request/response validation in `app/schemas/`.
- Keep the in-memory service unless the task explicitly asks for persistence. If swapping to a database, keep route contracts stable and replace service internals only.
- If replacing demo auth with real auth, update `app/api/deps.py` and the tests together.
- OpenAPI Swagger UI is at `/docs`; OpenAPI JSON is at `/api/v1/openapi.json`.
- Tests use FastAPI's `TestClient` via a shared fixture in `tests/conftest.py` — do not spin up a real server for tests.
