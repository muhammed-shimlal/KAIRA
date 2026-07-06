from abc import ABC, abstractmethod
from typing import Any, Dict
from backend.app.speech.models.models import VoiceDevice, AudioChunk

class SpeechWebSocketManager(ABC):
    """Manages all raw WebSockets connections from Voice Satellites."""

    @abstractmethod
    async def register_device(self, websocket: Any, device_info: Dict[str, Any]) -> VoiceDevice:
        pass

    @abstractmethod
    async def receive_audio(self, device_id: str) -> AudioChunk:
        pass

    @abstractmethod
    async def manage_sessions(self) -> None:
        pass

    @abstractmethod
    async def reconnect_device(self, device_id: str) -> None:
        pass

    @abstractmethod
    async def heartbeat(self, device_id: str) -> None:
        pass

    @abstractmethod
    async def disconnect_cleanup(self, device_id: str) -> None:
        pass
