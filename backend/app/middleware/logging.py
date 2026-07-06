import structlog
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = structlog.get_logger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Additional structured logging fields could be bound here
        # e.g., user_id, session_id in the future
        logger.info("Incoming request", method=request.method, path=request.url.path)
        response = await call_next(request)
        return response
