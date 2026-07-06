from abc import ABC, abstractmethod
from typing import Optional
from backend.app.speech.models.models import ConversationSession, VoiceDevice

class ConversationManager(ABC):
    """Manages the lifecycle of a spoken interaction from wake word to silence timeout."""

    @abstractmethod
    async def create_session(self, device: VoiceDevice) -> ConversationSession:
        pass

    @abstractmethod
    def track_active_conversations(self) -> list[ConversationSession]:
        pass

    @abstractmethod
    async def silence_timeout(self, session_id: str) -> None:
        pass

    @abstractmethod
    async def conversation_timeout(self, session_id: str) -> None:
        pass

    @abstractmethod
    async def session_cleanup(self, session_id: str) -> None:
        pass
