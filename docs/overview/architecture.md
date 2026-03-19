# Architecture

## High-Level Shape

The app is intentionally split into a few small layers:

- `app/main.py` creates the FastAPI app and wires global behavior.
- `app/api/routes/*.py` defines HTTP endpoints.
- `app/api/deps.py` centralizes shared dependencies such as auth and service access.
- `app/schemas/*.py` holds request and response models.
- `app/services/*.py` contains business logic.
- `tests/` covers behavior at the API layer.

## Request Flow

1. A request enters the FastAPI app in `app/main.py`.
2. Middleware attaches a request ID and measures response time.
3. The versioned router dispatches the request under `/api/v1`.
4. Dependencies resolve auth and retrieve `TaskService` from `app.state`.
5. Route handlers call service methods and return schema-shaped responses.
6. `ResourceNotFoundError` is converted into a JSON `404`.

## Startup Lifecycle

During app lifespan, `TaskService` is created and attached to `app.state.task_service`.

That gives route dependencies a single shared service instance without forcing global module state across the rest of the app.

## Why The Service Layer Matters Here

The route handlers in `app/api/routes/tasks.py` stay thin because filtering, creation, updates, and deletion all live in `app/services/task_service.py`.

That separation makes it easier to:

- replace in-memory storage later
- test behavior cleanly
- keep route files readable

## Current Limits

- persistence is in-memory only
- auth is a fixed demo token
- background tasks and async data access are not implemented yet
