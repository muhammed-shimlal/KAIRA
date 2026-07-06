import time
from fastapi import APIRouter, Depends
from backend.app.api.responses import HealthResponse
from backend.app.core.container import ServiceContainer, get_container
from backend.app.core.version import get_version
from backend.app.core.environment import get_environment
from backend.app.core.constants import APPLICATION_NAME

router = APIRouter()
startup_time = time.time()

@router.get("/health", response_model=HealthResponse)
async def health_check(container: ServiceContainer = Depends(get_container)):
    return HealthResponse(
        status="ok",
        version=get_version(),
        uptime=round(time.time() - startup_time, 2),
        environment=get_environment(),
        application=APPLICATION_NAME
    )
