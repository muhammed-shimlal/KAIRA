import structlog
from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from backend.app.core.exceptions import KairaException
from backend.app.api.responses import ErrorResponse

logger = structlog.get_logger(__name__)

def add_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(KairaException)
    async def kaira_exception_handler(request: Request, exc: KairaException):
        logger.error("KAIRA exception caught", error=exc.message, type=type(exc).__name__)
        return JSONResponse(
            status_code=400,
            content=ErrorResponse(status="error", message=exc.message, code=type(exc).__name__).model_dump()
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error("Unhandled exception caught", error=str(exc))
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(status="error", message="Internal Server Error").model_dump()
        )
