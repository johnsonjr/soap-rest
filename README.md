# FastAPI MVP Sample

This is a small FastAPI project that demonstrates the patterns people usually want in an MVP without forcing database or cloud setup on day one.

## What It Covers

- app configuration with environment variables
- API versioning (`/api/v1`)
- modular routers
- dependency injection
- simple bearer-token auth
- request middleware (`X-Request-ID`, processing time)
- custom exception handling
- CRUD endpoints
- filtering and pagination
- Pydantic request and response models
- startup lifecycle with seeded demo data
- pytest-based API tests

## Project Structure

```text
app/
  api/
    deps.py
    router.py
    routes/
      auth.py
      health.py
      tasks.py
  core/
    config.py
  schemas/
    auth.py
    common.py
    task.py
  services/
    task_service.py
  exceptions.py
  main.py
tests/
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open:

- docs: <http://127.0.0.1:8000/docs>
- OpenAPI JSON: <http://127.0.0.1:8000/api/v1/openapi.json>

## Demo Flow

1. Get a demo token:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/demo-login \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@example.com","full_name":"Demo User"}'
```

2. Use the returned token:

```bash
curl http://127.0.0.1:8000/api/v1/tasks \
  -H "Authorization: Bearer demo-token"
```

3. Create a task:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer demo-token" \
  -d '{
    "title":"Ship MVP",
    "description":"Build the first version quickly",
    "priority":"high",
    "tags":["mvp","launch"]
  }'
```

## Why This Shape Works For An MVP

- It keeps the app easy to run locally.
- It separates route logic from business logic.
- It leaves obvious extension points for a real database, real auth, and background jobs.
- It is small enough to understand in one sitting.

## Good Next Steps

- replace the in-memory service with SQLAlchemy and Postgres
- add real JWT auth
- add Alembic migrations
- add async background work
- add CI linting and type checks
