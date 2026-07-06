from abc import ABC, abstractmethod
from typing import Any
from backend.app.providers.models.common import ProviderHealth

class TranslationProvider(ABC):
    @abstractmethod
    async def initialize(self) -> None: pass

    @abstractmethod
    async def translate(self, text: str, source_lang: str, target_lang: str) -> str: pass

    @abstractmethod
    async def detect_language(self, text: str) -> str: pass

    @abstractmethod
    async def health(self) -> ProviderHealth: pass

    @abstractmethod
    async def shutdown(self) -> None: pass
