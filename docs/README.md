# FastAPI MVP Sample

> A lightweight FastAPI project designed to explore the building blocks of an MVP without dragging in database and infrastructure setup on day one.

## What This Repo Demonstrates

- environment-based configuration
- app startup and lifespan wiring
- modular versioned routing
- dependency injection
- protected endpoints with demo bearer auth
- middleware for request metadata
- custom exception handling
- schema-driven CRUD
- filtering and pagination
- API-focused pytest coverage

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

## Preview The Docs Site

```bash
python3 -m http.server 8080 -d docs
```

Then open `http://127.0.0.1:8080`.

## Open The App

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/api/v1/openapi.json`

## Recommended Reading Path

1. Start with [Getting Started](overview/getting-started.md)
2. Move to [Architecture](overview/architecture.md)
3. Review [API Reference](reference/api.md)
4. Explore [Testing](guides/testing.md)
5. Check [Roadmap](roadmap.md) for likely next steps

## Current Tradeoff

The app uses an in-memory `TaskService`, which keeps the sample easy to understand and easy to run. It is not intended for production persistence.
