from abc import ABC, abstractmethod
from backend.app.providers.models.news import NewsRequest, NewsResponse
from backend.app.providers.models.common import ProviderHealth

class NewsProvider(ABC):
    """Base interface for News integrations."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def get_news(self, request: NewsRequest) -> NewsResponse:
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        pass
