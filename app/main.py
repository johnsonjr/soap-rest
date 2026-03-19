from contextlib import asynccontextmanager
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.core.config import get_settings
from app.exceptions import ResourceNotFoundError
from app.schemas.common import ErrorResponse
from app.services.task_service import TaskService

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.task_service = TaskService(seed_demo_data=settings.seed_demo_data)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url=f"{settings.api_v1_prefix}/openapi.json",
)


@app.middleware("http")
async def attach_request_context(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    request.state.request_id = request_id
    start = perf_counter()

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{perf_counter() - start:.4f}"
    return response


@app.exception_handler(ResourceNotFoundError)
async def handle_not_found(request: Request, exc: ResourceNotFoundError) -> JSONResponse:
    payload = ErrorResponse(
        detail=str(exc),
        request_id=getattr(request.state, "request_id", None),
    )
    return JSONResponse(status_code=404, content=payload.model_dump())


@app.get("/", tags=["meta"])
def read_root() -> dict[str, object]:
    return {
        "message": "FastAPI MVP sample is running.",
        "docs": "/docs",
        "openapi": f"{settings.api_v1_prefix}/openapi.json",
        "concepts": [
            "config",
            "routers",
            "dependencies",
            "auth",
            "middleware",
            "error-handling",
            "crud",
            "pagination",
            "tests",
        ],
    }


app.include_router(api_router, prefix=settings.api_v1_prefix)
