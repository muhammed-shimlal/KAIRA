from abc import ABC, abstractmethod
from backend.app.providers.models.speech import AudioRequest, AudioResponse
from backend.app.providers.models.common import ProviderHealth

class SpeechToTextProvider(ABC):
    """Base interface for STT capabilities."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def transcribe(self, request: AudioRequest) -> AudioResponse:
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        pass

class TextToSpeechProvider(ABC):
    """Base interface for TTS capabilities."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def synthesize(self, request: AudioRequest) -> AudioResponse:
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        pass
