from abc import ABC, abstractmethod
from typing import AsyncGenerator

class SpeechSynthesizer(ABC):
    """Abstract interface bridging the Speech Pipeline to the Provider Layer TTS."""

    @abstractmethod
    async def initialize(self) -> None:
        pass

    @abstractmethod
    async def synthesize(self, text: str) -> bytes:
        pass

    @abstractmethod
    async def stream_synthesize(self, text: str) -> AsyncGenerator[bytes, None]:
        pass

    @abstractmethod
    async def shutdown(self) -> None:
        pass
