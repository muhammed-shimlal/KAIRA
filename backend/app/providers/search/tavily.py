from typing import List
from backend.app.providers.base.search import SearchProvider
from backend.app.providers.models.search import SearchRequest, SearchResponse, SearchResult
from backend.app.providers.models.common import ProviderHealth

class TavilyAdapter(SearchProvider):
    NAME = "tavily"

    def capabilities(self) -> List[str]:
        return ["WEB_SEARCH", "NEWS_SEARCH", "FACT_LOOKUP"]

    async def initialize(self, cred_manager=None) -> None:
        self.cred_manager = cred_manager

    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(
            provider=self.NAME,
            query=request.query,
            results=[
                SearchResult(provider=self.NAME, title="Tavily Result 1", url="https://tavily.com/1", snippet="Snippet 1", score=0.95),
            ]
        )

    async def health(self) -> ProviderHealth:
        return ProviderHealth()

    async def close(self) -> None:
        pass
