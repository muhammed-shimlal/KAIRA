import os
import httpx
import structlog
from backend.app.providers.base.translation import TranslationProvider
from backend.app.providers.models.common import ProviderHealth, HealthStatus
from backend.app.services.language.exceptions import TranslationException, DetectionException
from backend.app.providers.exceptions import ProviderAuthenticationError, ProviderUnavailableError

logger = structlog.get_logger(__name__)

class SarvamTranslationProvider(TranslationProvider):
    def __init__(self):
        self.api_key = os.getenv("SARVAM_API_KEY")
        self.translate_url = "https://api.sarvam.ai/translate"
        self.client = None

    async def initialize(self) -> None:
        if not self.api_key:
            raise ProviderAuthenticationError("SARVAM_API_KEY is not set.")
        self.client = httpx.AsyncClient(
            headers={"api-subscription-key": self.api_key, "Content-Type": "application/json"},
            timeout=30.0
        )
        logger.info("SarvamTranslationProvider initialized.")

    async def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not self.client:
            raise ProviderUnavailableError("Provider not initialized.")
        try:
            payload = {
                "input": text,
                "source_language_code": source_lang,
                "target_language_code": target_lang,
                "speaker_gender": "Female",
                "mode": "formal",
                "model": "sarvam-translate"
            }
            response = await self.client.post(self.translate_url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("translated_text", "")
        except Exception as e:
            logger.error("Sarvam Translation Exception", error=str(e))
            raise TranslationException(f"Failed to translate: {str(e)}")

    async def detect_language(self, text: str) -> str:
        # Standard fallback if not natively supported, or if Sarvam supports language detection API:
        # We mock this returning 'unknown' if unavailable, relying on the local detector first.
        return "unknown"

    async def health(self) -> ProviderHealth:
        if self.client:
            return ProviderHealth(status=HealthStatus.HEALTHY, details="Initialized")
        return ProviderHealth(status=HealthStatus.UNAVAILABLE, details="Not initialized")

    async def shutdown(self) -> None:
        if self.client:
            await self.client.aclose()
            self.client = None
