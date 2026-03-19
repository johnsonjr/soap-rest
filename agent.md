# Agent Guide

## Repo Purpose

This repository is a small FastAPI MVP sample. It is intentionally simple to run locally and intentionally structured to demonstrate the common layers an MVP usually needs:

- configuration
- versioned routing
- dependency injection
- demo auth
- middleware
- exception handling
- CRUD
- filtering and pagination
- API tests

The app currently uses an in-memory service instead of a database so the project stays easy to explore.

## Stack

- Python `>=3.10`
- FastAPI
- Pydantic and `pydantic-settings`
- Uvicorn
- Pytest with FastAPI `TestClient`

## Current Architecture

- `app/main.py`
  - creates the FastAPI app
  - registers middleware
  - installs the not-found exception handler
  - initializes `TaskService` during app lifespan
  - mounts the API router under `/api/v1`
- `app/core/config.py`
  - stores env-backed app settings
- `app/api/router.py`
  - combines route modules
- `app/api/routes/`
  - `health.py` for liveness
  - `auth.py` for demo login
  - `tasks.py` for protected CRUD endpoints
- `app/api/deps.py`
  - shared dependencies
  - demo bearer-token auth
  - `TaskService` lookup from `app.state`
- `app/schemas/`
  - request and response models
- `app/services/task_service.py`
  - in-memory task business logic
  - seeded demo data for the demo user
- `tests/`
  - API-level tests for health, auth, and task CRUD

## Behavior To Preserve

- API routes are versioned under `/api/v1`
- OpenAPI JSON is served from `/api/v1/openapi.json`
- Swagger UI is served from `/docs`
- the app stores the service instance at `app.state.task_service`
- protected routes require `Authorization: Bearer demo-token` unless settings change
- `ResourceNotFoundError` becomes a JSON `404` with `detail` and `request_id`
- middleware adds `X-Request-ID` and `X-Process-Time` headers

## Working Conventions

- Keep route handlers thin. Put business rules in `app/services`.
- Put request and response validation in `app/schemas`.
- Reuse dependencies from `app/api/deps.py` instead of re-implementing auth or service lookup in routes.
- When adding a new resource, follow the existing pattern:
  - add schemas
  - add service logic
  - add a route module
  - register it in `app/api/router.py`
  - add tests
  - update `README.md` if the external API changes
- Keep the in-memory approach unless the task is explicitly about adding persistence.
- Ignore generated `__pycache__` files; they are not source of truth.

## Useful Commands

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
python3 -m pytest
python3 -m compileall app tests
```

## Extension Notes

- If you replace the in-memory store with a database, keep the current route contracts stable first and swap the service internals second.
- If you replace demo auth with real auth, update both `app/api/deps.py` and the tests together.
- There is no lint or type-check tooling configured yet, so do not assume Ruff, Black, or mypy are part of the workflow unless they are added explicitly.
