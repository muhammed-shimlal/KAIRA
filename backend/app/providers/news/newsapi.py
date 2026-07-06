from backend.app.providers.base.news import NewsProvider
from backend.app.providers.models.news import NewsRequest, NewsResponse
from backend.app.providers.models.common import ProviderHealth

class NewsapiProvider(NewsProvider):
    async def initialize(self) -> None: raise NotImplementedError()
    async def get_news(self, request: NewsRequest) -> NewsResponse: raise NotImplementedError()
    async def health(self) -> ProviderHealth: raise NotImplementedError()
