from typing import List
from backend.app.providers.base.media import MediaProvider
from backend.app.providers.models.search import SearchRequest, SearchResponse, SearchResult
from backend.app.providers.models.common import ProviderHealth

class YouTubeAdapter(MediaProvider):
    NAME = "youtube"

    def capabilities(self) -> List[str]:
        return ["VIDEO_SEARCH", "LIVE_STREAMS"]

    async def initialize(self, cred_manager=None) -> None:
        self.cred_manager = cred_manager

    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(
            provider=self.NAME,
            query=request.query,
            results=[
                SearchResult(provider=self.NAME, title="Video", url="https://youtube.com/watch?v=123", snippet="A video", score=1.0, content_type="video/mp4"),
            ]
        )

    async def health(self) -> ProviderHealth:
        return ProviderHealth()

    async def close(self) -> None:
        pass
