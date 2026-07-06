from fastapi import FastAPI
from backend.app.core.lifespan import lifespan
from backend.app.core.constants import APPLICATION_NAME
from backend.app.core.version import get_version
from backend.app.api.router import api_router
from backend.app.middleware.request_id import RequestIdMiddleware
from backend.app.middleware.timing import TimingMiddleware
from backend.app.middleware.logging import LoggingMiddleware
from backend.app.middleware.error_handler import add_exception_handlers

def create_app() -> FastAPI:
    app = FastAPI(
        title=APPLICATION_NAME,
        version=get_version(),
        lifespan=lifespan
    )

    # Add Middlewares (order matters: outer to inner)
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(TimingMiddleware)
    app.add_middleware(LoggingMiddleware)

    # Exception Handlers
    add_exception_handlers(app)

    # Routers
    app.include_router(api_router)

    return app
