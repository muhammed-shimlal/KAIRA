from typing import List
from backend.app.providers.base.knowledge import KnowledgeProvider
from backend.app.providers.models.search import SearchRequest, SearchResponse, SearchResult
from backend.app.providers.models.common import ProviderHealth

class WikipediaAdapter(KnowledgeProvider):
    NAME = "wikipedia"

    def capabilities(self) -> List[str]:
        return ["ENCYCLOPEDIA", "FACT_LOOKUP"]

    async def initialize(self, cred_manager=None) -> None:
        pass # Credential less

    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(
            provider=self.NAME,
            query=request.query,
            results=[
                SearchResult(provider=self.NAME, title="Wikipedia Topic", url="https://wikipedia.org/wiki/Topic", snippet="Knowledge graph data", score=1.0),
            ]
        )

    async def health(self) -> ProviderHealth:
        return ProviderHealth()

    async def close(self) -> None:
        pass
