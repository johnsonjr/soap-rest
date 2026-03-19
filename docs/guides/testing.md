# Testing

## Current Test Scope

The test suite uses FastAPI `TestClient` and covers:

- health endpoint behavior
- demo login behavior
- protected route authorization
- task CRUD flow

## Test Fixtures

`tests/conftest.py` provides:

- `client` for a shared test client
- `auth_headers` for authenticated task requests

## Run Tests

```bash
python3 -m pytest
```

## Current Philosophy

The tests are API-oriented rather than unit-heavy. That is a good fit for this repo because the main goal is to explore how the application behaves from the outside.

## Good Next Additions

- validation error tests
- pagination edge cases
- filtering combinations
- startup seeding expectations
- request header assertions for middleware behavior
