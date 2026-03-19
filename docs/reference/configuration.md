# Configuration

## Settings Source

Application settings are defined in `app/core/config.py` using `pydantic-settings`.

The app reads from `.env` when present.

## Supported Settings

- `APP_NAME`
- `APP_VERSION`
- `ENV`
- `DEBUG`
- `SEED_DEMO_DATA`
- `DEMO_TOKEN`
- `ALLOW_SIGNUP`

## Example Env File

```env
APP_NAME=FastAPI MVP Sample
APP_VERSION=0.1.0
ENV=local
DEBUG=true
SEED_DEMO_DATA=true
DEMO_TOKEN=demo-token
ALLOW_SIGNUP=true
```

## Notes

- the API prefix is currently defined in code as `/api/v1`
- the demo token defaults to `demo-token`
- extra environment variables are ignored
