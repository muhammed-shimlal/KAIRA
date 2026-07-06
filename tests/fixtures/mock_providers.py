from typing import List
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.base.speech import SpeechToTextProvider
from backend.app.providers.base.search import SearchProvider
from backend.app.providers.models.common import ProviderHealth, HealthStatus, ModelInfo, UsageInfo
from backend.app.providers.models.ai import ChatRequest, ChatResponse, Message
from backend.app.providers.models.speech import AudioRequest, AudioResponse
from backend.app.providers.models.search import SearchRequest, SearchResponse

class MockAIProvider(AIProvider):
    async def initialize(self) -> None: pass
    async def chat(self, request: ChatRequest) -> ChatResponse:
        return ChatResponse(message=Message(role="assistant", content="mock"), usage=UsageInfo())
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)
    async def models(self) -> List[ModelInfo]:
        return []
    async def close(self) -> None: pass

class MockSpeechProvider(SpeechToTextProvider):
    async def initialize(self) -> None: pass
    async def transcribe(self, request: AudioRequest) -> AudioResponse:
        return AudioResponse(text="mock transcription")
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)

class MockSearchProvider(SearchProvider):
    async def initialize(self) -> None: pass
    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(results=["mock result"])
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)
