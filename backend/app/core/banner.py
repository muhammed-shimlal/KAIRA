import structlog
import sys
import time
from backend.app.core.version import get_version
from backend.app.core.environment import get_environment

logger = structlog.get_logger(__name__)

def print_banner(start_time: float) -> None:
    version = get_version()
    env = get_environment()
    py_version = sys.version.split(' ')[0]
    duration = round((time.time() - start_time) * 1000, 2)

    banner = f"""
    ================================================
    KAIRA - AI Home Operating System
    ================================================
    Version          : {version}
    Environment      : {env}
    Python Version   : {py_version}
    Configuration    : Loaded successfully
    Startup Time     : {duration} ms
    ================================================
    """
    print(banner)
    logger.info("KAIRA system started", version=version, environment=env)
