import os
import httpx
import structlog
from typing import Optional, AsyncGenerator
from backend.app.providers.base.speech import SpeechToTextProvider, TextToSpeechProvider
from backend.app.providers.exceptions import ProviderAuthenticationError, ProviderUnavailableError

logger = structlog.get_logger(__name__)

class SarvamSpeechProvider(SpeechToTextProvider, TextToSpeechProvider):
    def __init__(self):
        self.stt_url = "https://api.sarvam.ai/speech-to-text-translate"
        self.tts_url = "https://api.sarvam.ai/text-to-speech"
        self.client = None
        self.cred_manager = None

    async def initialize(self, cred_manager=None) -> None:
        self.cred_manager = cred_manager
        # Fallback to direct .env if cred manager doesn't track Sarvam yet
        self.client = httpx.AsyncClient(timeout=30.0)

    async def _get_key(self) -> str:
        if self.cred_manager:
            try:
                _, key = await self.cred_manager.acquire("sarvam")
                return key
            except Exception:
                pass
        return os.getenv("SARVAM_API_KEY", "")

    async def transcribe(self, audio_data: bytes, language: str = "hi-IN") -> str:
        api_key = await self._get_key()
        if not api_key: raise ProviderAuthenticationError("SARVAM_API_KEY missing")

        files = {"file": ("audio.wav", audio_data, "audio/wav")}
        data = {"prompt": "", "model": "saaras:v1"}
        headers = {"api-subscription-key": api_key}

        try:
            response = await self.client.post(self.stt_url, files=files, data=data, headers=headers)
            response.raise_for_status()
            return response.json().get("transcript", "")
        except Exception as e:
            logger.error("STT Failed", error=str(e))
            raise ProviderUnavailableError("Sarvam STT failed")

    async def synthesize(self, text: str, language: str = "hi-IN") -> bytes:
        api_key = await self._get_key()
        if not api_key: raise ProviderAuthenticationError("SARVAM_API_KEY missing")

        payload = {
            "inputs": [text],
            "target_language_code": language,
            "speaker": "meera",
            "pitch": 0,
            "pace": 1.0,
            "loudness": 1.5,
            "speech_sample_rate": 16000,
            "enable_preprocessing": True,
            "model": "bulbul:v1"
        }
        headers = {"api-subscription-key": api_key, "Content-Type": "application/json"}

        try:
            response = await self.client.post(self.tts_url, json=payload, headers=headers)
            response.raise_for_status()
            import base64
            b64_audio = response.json()["audios"][0]
            return base64.b64decode(b64_audio)
        except Exception as e:
            logger.error("TTS Failed", error=str(e))
            raise ProviderUnavailableError("Sarvam TTS failed")

    async def stream_transcribe(self, audio_stream: AsyncGenerator[bytes, None], language: str = "en-IN") -> AsyncGenerator[str, None]: pass
    async def stream_synthesize(self, text: str, language: str = "en-IN") -> AsyncGenerator[bytes, None]: pass
    async def shutdown(self) -> None:
        if self.client: await self.client.aclose()
