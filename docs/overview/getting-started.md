# Getting Started

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run The API

```bash
uvicorn app.main:app --reload
```

The app entrypoint is `app.main:app`.

## Useful URLs

- root: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/api/v1/openapi.json`
- health: `http://127.0.0.1:8000/api/v1/health`

## Demo Login

Use the demo auth endpoint to get the sample bearer token:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/demo-login \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@example.com","full_name":"Demo User"}'
```

Expected token: `demo-token`

## First Protected Request

```bash
curl http://127.0.0.1:8000/api/v1/tasks \
  -H "Authorization: Bearer demo-token"
```

## Verify The Project

```bash
python3 -m pytest
python3 -m compileall app tests
```
