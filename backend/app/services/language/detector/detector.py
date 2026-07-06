from backend.app.services.language.models.models import LanguageResult
from backend.app.core.events import EventBus
from backend.app.services.language.events import LanguageEvents

class LanguageDetector:
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus

    def detect(self, text: str) -> LanguageResult:
        # Mock detection logic
        # In reality, this would use langid, fasttext, or provider APIs
        is_malayalam = any("ഀ" <= c <= "ൿ" for c in text)
        is_english = any("a" <= c.lower() <= "z" for c in text)

        primary = "ml-IN" if is_malayalam else "en-US"
        mixed = is_malayalam and is_english

        result = LanguageResult(
            confidence=0.95,
            primary_language=primary,
            secondary_language="en-US" if mixed else None,
            mixed_language=mixed
        )

        self.event_bus.publish(
            LanguageEvents.LANGUAGE_DETECTED, 
            primary=result.primary_language, 
            mixed=result.mixed_language
        )
        return result
