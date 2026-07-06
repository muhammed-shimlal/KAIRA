from backend.app.providers.base.translation import TranslationProvider
from backend.app.providers.models.common import ProviderHealth, HealthStatus

class FakeTranslationProvider(TranslationProvider):
    async def initialize(self) -> None: pass
    async def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        return f"Translated({text})"
    async def detect_language(self, text: str) -> str:
        return "en-US"
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)
    async def shutdown(self) -> None: pass
