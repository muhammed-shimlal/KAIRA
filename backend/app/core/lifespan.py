import time
from contextlib import asynccontextmanager
from fastapi import FastAPI

from backend.app.core.settings import AppSettings
from backend.app.core.logging import setup_logging
from backend.app.core.banner import print_banner
from backend.app.core.state import get_app_state
from backend.app.core.container import ServiceContainer
from backend.app.core.events import EventBus
from backend.app.config.manager import ConfigManager
from backend.app.providers.registry import ProviderRegistry

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_time = time.time()

    # 1. Setup basic logging
    setup_logging(log_level="INFO")

    # 2. Setup dependency container and state
    state = get_app_state(app)
    container = ServiceContainer()

    # 3. Load configurations
    config_manager = ConfigManager()
    container.register_config_manager(config_manager)

    # 4. Setup Event Bus
    event_bus = EventBus()
    container.register_event_bus(event_bus)

    # 5. Setup Provider Registry
    provider_registry = ProviderRegistry()
    container.register_provider_registry(provider_registry)

    # Assign container to state
    state.container = container

    # 6. Publish system started event
    event_bus.publish(EventBus.__module__ + ".SystemEvents.SYSTEM_STARTED")

    # 7. Print startup banner
    print_banner(start_time)

    yield

    # Shutdown sequence
    event_bus.publish(EventBus.__module__ + ".SystemEvents.SYSTEM_SHUTDOWN")
    # Clean up resources if necessary
