# API Reference

## Base Routes

- `GET /`
- `GET /api/v1/health`
- `POST /api/v1/auth/demo-login`
- `GET /api/v1/tasks`
- `POST /api/v1/tasks`
- `GET /api/v1/tasks/{task_id}`
- `PATCH /api/v1/tasks/{task_id}`
- `DELETE /api/v1/tasks/{task_id}`

## Authentication

Protected task endpoints require:

```http
Authorization: Bearer demo-token
```

## Task List Query Parameters

- `status`: optional task status filter
- `q`: optional text search
- `limit`: default `20`, max `100`
- `offset`: default `0`

## Demo Login Example

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/demo-login \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@example.com","full_name":"Demo User"}'
```

## Create Task Example

```bash
curl -X POST http://127.0.0.1:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer demo-token" \
  -d '{
    "title":"Ship MVP",
    "description":"Build the first useful release",
    "priority":"high",
    "tags":["mvp","launch"]
  }'
```

## Interactive Docs

If the app is running, the most accurate live API reference is the generated Swagger UI at `http://127.0.0.1:8000/docs`.
