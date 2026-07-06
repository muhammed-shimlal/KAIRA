from abc import ABC, abstractmethod

class TransliterationService(ABC):
    """Interface for converting script (e.g. Manglish to Malayalam script)."""

    @abstractmethod
    def transliterate(self, text: str, source_script: str, target_script: str) -> str:
        pass
