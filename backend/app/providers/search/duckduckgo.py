from backend.app.providers.base.search import SearchProvider
from backend.app.providers.models.search import SearchRequest, SearchResponse
from backend.app.providers.models.common import ProviderHealth

class DuckDuckGoSearchProvider(SearchProvider):
    async def initialize(self) -> None: raise NotImplementedError()
    async def search(self, request: SearchRequest) -> SearchResponse: raise NotImplementedError()
    async def health(self) -> ProviderHealth: raise NotImplementedError()
