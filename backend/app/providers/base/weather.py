from abc import ABC, abstractmethod
from backend.app.providers.models.weather import WeatherRequest, WeatherResponse
from backend.app.providers.models.common import ProviderHealth

class WeatherProvider(ABC):
    """Base interface for Weather APIs."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def get_weather(self, request: WeatherRequest) -> WeatherResponse:
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        pass
