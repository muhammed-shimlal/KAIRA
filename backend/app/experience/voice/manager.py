from abc import ABC, abstractmethod
from typing import Any

class VoiceManager(ABC):
    """Manages speech output rules without doing the TTS conversion."""

    @abstractmethod
    def prepare_speech_output(self, skill_result: Any) -> str:
        """Extract and prepare the text meant for spoken output."""
        pass

    @abstractmethod
    def get_speech_priority(self) -> int:
        pass

    @abstractmethod
    def determine_interruption_rules(self) -> str:
        pass
