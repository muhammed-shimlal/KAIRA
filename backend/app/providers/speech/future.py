from backend.app.providers.base.speech import SpeechToTextProvider, TextToSpeechProvider
from backend.app.providers.models.speech import AudioRequest, AudioResponse
from backend.app.providers.models.common import ProviderHealth

class FutureSpeechProvider(SpeechToTextProvider, TextToSpeechProvider):
    async def initialize(self) -> None: raise NotImplementedError()
    async def transcribe(self, request: AudioRequest) -> AudioResponse: raise NotImplementedError()
    async def synthesize(self, request: AudioRequest) -> AudioResponse: raise NotImplementedError()
    async def health(self) -> ProviderHealth: raise NotImplementedError()
