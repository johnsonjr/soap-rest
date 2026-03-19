# Services and Schemas

## Schemas

Schemas live under `app/schemas/` and describe both input and output shapes.

Current examples:

- `auth.py` for login request and token response
- `common.py` for shared error payloads
- `task.py` for task models, enums, list response, and update payloads

The task models show a common MVP pattern:

- `TaskBase` for shared fields
- `TaskCreate` for create requests
- `TaskUpdate` for partial updates
- `Task` for persisted response shape

## Services

`app/services/task_service.py` is the business layer for task operations.

It currently handles:

- seed data on startup
- task creation
- task retrieval
- task updates
- task deletion
- text filtering
- status filtering
- limit and offset pagination

## Why This Split Helps

Keeping route files thin and service files behavior-focused makes future refactors easier. A database-backed implementation can usually preserve schemas and route signatures while changing only the service internals.

## Extension Advice

When adding a new resource, try to follow the same pattern:

1. add schemas first
2. implement service behavior
3. expose route handlers
4. register the router
5. test the full flow
