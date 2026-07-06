from backend.app.providers.provider_manager import ProviderManager
from backend.app.services.language.cache.cache import TranslationCache
from backend.app.core.events import EventBus
from backend.app.services.language.events import LanguageEvents
from backend.app.services.language.exceptions import TranslationException
import structlog

logger = structlog.get_logger(__name__)

class TranslationManager:
    def __init__(self, provider_manager: ProviderManager, cache: TranslationCache, event_bus: EventBus):
        self.provider_manager = provider_manager
        self.cache = cache
        self.event_bus = event_bus

    async def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if source_lang == target_lang:
            return text

        cached = self.cache.get(text, source_lang, target_lang)
        if cached:
            return cached

        provider = self.provider_manager.registry.get("translation.default")
        if not provider:
            raise TranslationException("No translation provider available.")

        self.event_bus.publish(LanguageEvents.TRANSLATION_STARTED, source=source_lang, target=target_lang)

        try:
            translated = await provider.translate(text, source_lang, target_lang)
            self.cache.set(text, source_lang, target_lang, translated)
            self.event_bus.publish(LanguageEvents.TRANSLATION_COMPLETED)
            return translated
        except Exception as e:
            logger.error("Translation Failed", error=str(e))
            raise TranslationException(f"Translation failed: {str(e)}")
