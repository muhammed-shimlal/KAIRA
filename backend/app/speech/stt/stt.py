from abc import ABC, abstractmethod
from typing import AsyncGenerator
from backend.app.speech.models.models import SpeechRequest, SpeechResponse

class SpeechRecognizer(ABC):
    """Abstract interface bridging the Speech Pipeline to the Provider Layer (e.g. Sarvam STT)."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def transcribe(self, request: SpeechRequest) -> SpeechResponse:
        pass

    @abstractmethod
    async def stream_transcribe(self, request: SpeechRequest) -> AsyncGenerator[str, None]:
        pass

    @abstractmethod
    async def shutdown(self) -> None:
        pass
