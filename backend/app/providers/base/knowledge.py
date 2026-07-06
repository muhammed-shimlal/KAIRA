from abc import ABC, abstractmethod
from typing import List
from backend.app.providers.models.search import SearchRequest, SearchResponse
from backend.app.providers.models.common import ProviderHealth

class KnowledgeProvider(ABC):
    """Base interface for Knowledge extraction capabilities."""

    @abstractmethod
    def capabilities(self) -> List[str]:
        """Returns capabilities like ['ENCYCLOPEDIA', 'FACT_LOOKUP']"""
        pass

    @abstractmethod
    async def initialize(self, cred_manager=None) -> None:
        pass

    @abstractmethod
    async def search(self, request: SearchRequest) -> SearchResponse:
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        pass

    @abstractmethod
    async def close(self) -> None:
        pass
