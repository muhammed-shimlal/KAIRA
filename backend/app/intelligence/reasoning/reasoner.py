from abc import ABC, abstractmethod
from typing import Any

class Reasoner(ABC):
    """Abstract base class for advanced AI reasoning steps."""

    @abstractmethod
    async def reason(self, context: Any) -> Any:
        pass
