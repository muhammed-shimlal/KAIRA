from backend.app.providers.base.maps import MapsProvider
from backend.app.providers.models.maps import MapsRequest, MapsResponse
from backend.app.providers.models.common import ProviderHealth

class OpenstreetmapProvider(MapsProvider):
    async def initialize(self) -> None: raise NotImplementedError()
    async def get_directions(self, request: MapsRequest) -> MapsResponse: raise NotImplementedError()
    async def health(self) -> ProviderHealth: raise NotImplementedError()
