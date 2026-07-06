from abc import ABC, abstractmethod
from typing import List
from backend.app.providers.base.ai import AIProvider

class FailoverStrategy(ABC):
    """Interface for automatic provider failover."""

    @abstractmethod
    def select_next_provider(self, available_providers: List[AIProvider]) -> AIProvider:
        """Determines the next provider to use based on priority and health."""
        pass
