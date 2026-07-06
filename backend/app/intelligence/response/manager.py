from abc import ABC, abstractmethod
from typing import Any
from backend.app.intelligence.response.models import ResponseRequirement

class ResponseManager(ABC):
    """Abstract base class defining the requirements of a response before it goes to the Experience Engine."""

    @abstractmethod
    async def prepare_response_requirements(self, decision: Any) -> ResponseRequirement:
        pass
