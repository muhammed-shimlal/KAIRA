from typing import Optional, Any
from fastapi import Request

class ServiceContainer:
    """Lightweight dependency injection container."""
    def __init__(self):
        self.config_manager = None
        self.provider_registry = None
        self.event_bus = None

    def register_config_manager(self, manager: Any) -> None:
        self.config_manager = manager

    def register_provider_registry(self, registry: Any) -> None:
        self.provider_registry = registry

    def register_event_bus(self, bus: Any) -> None:
        self.event_bus = bus

def get_container(request: Request) -> ServiceContainer:
    return request.app.state.kaira.container
