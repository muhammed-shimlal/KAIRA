from abc import ABC, abstractmethod
from backend.app.speech.models.models import AudioChunk

class CircularAudioBuffer(ABC):
    """Thread-safe memory buffer holding recent raw PCM audio chunks."""

    @abstractmethod
    def append_audio(self, chunk: AudioChunk) -> None:
        pass

    @abstractmethod
    def read_chunks(self) -> bytes:
        pass

    @abstractmethod
    def flush(self) -> bytes:
        pass

    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def track_duration(self) -> float:
        pass

    @abstractmethod
    def track_sample_count(self) -> int:
        pass
