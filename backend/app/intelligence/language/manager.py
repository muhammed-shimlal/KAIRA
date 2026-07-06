from abc import ABC, abstractmethod
from backend.app.intelligence.language.models import SupportedLanguage

class LanguageDetector(ABC):
    @abstractmethod
    async def detect(self, text: str) -> SupportedLanguage:
        pass

class LanguageSelector(ABC):
    @abstractmethod
    async def select_output_language(self, input_language: SupportedLanguage, user_preference: SupportedLanguage) -> SupportedLanguage:
        pass

class LanguageManager(ABC):
    @abstractmethod
    async def process_language(self, text: str) -> SupportedLanguage:
        pass
