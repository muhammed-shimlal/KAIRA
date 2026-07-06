from backend.app.providers.base.weather import WeatherProvider
from backend.app.providers.models.weather import WeatherRequest, WeatherResponse
from backend.app.providers.models.common import ProviderHealth

class OpenweatherProvider(WeatherProvider):
    async def initialize(self) -> None: raise NotImplementedError()
    async def get_weather(self, request: WeatherRequest) -> WeatherResponse: raise NotImplementedError()
    async def health(self) -> ProviderHealth: raise NotImplementedError()
