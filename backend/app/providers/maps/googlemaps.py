from typing import List
from backend.app.providers.base.maps import MapsProvider
from backend.app.providers.models.search import SearchRequest, SearchResponse, SearchResult
from backend.app.providers.models.common import ProviderHealth

class GoogleMapsAdapter(MapsProvider):
    NAME = "googlemaps"

    def capabilities(self) -> List[str]:
        return ["PLACES", "DIRECTIONS", "GEOCODING"]

    async def initialize(self, cred_manager=None) -> None:
        self.cred_manager = cred_manager

    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(
            provider=self.NAME,
            query=request.query,
            results=[
                SearchResult(provider=self.NAME, title="Location", url="https://maps.google.com/?q=Location", snippet="A place", score=1.0),
            ]
        )

    async def health(self) -> ProviderHealth:
        return ProviderHealth()

    async def close(self) -> None:
        pass
