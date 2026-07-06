from typing import List
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.base.speech import SpeechToTextProvider
from backend.app.providers.base.search import SearchProvider
from backend.app.providers.models.common import ProviderHealth, HealthStatus, ModelInfo, UsageInfo
from backend.app.providers.models.ai import ChatRequest, ChatResponse, Message
from backend.app.providers.models.speech import AudioRequest, AudioResponse
from backend.app.providers.models.search import SearchRequest, SearchResponse
from backend.app.providers.models.metadata import ProviderMetadata, Capability, Priority

class FakeAIProvider(AIProvider):
    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            name="fake", vendor="tests", provider_type="ai",
            supported_models=["fake-model"],
            supports_streaming=True, supports_images=False,
            supports_tools=False, supports_function_calling=False,
            supports_vision=False, supports_audio=False, supports_reasoning=False,
            api_version="1.0",
            capabilities=[Capability.CHAT],
            priority=Priority.PRIMARY
        )
    async def initialize(self) -> None: pass
    async def chat(self, request: ChatRequest) -> ChatResponse:
        return ChatResponse(message=Message(role="assistant", content="mock"), usage=UsageInfo())
    async def stream_chat(self, request: ChatRequest):
        yield ChatResponse(message=Message(role="assistant", content="mock"), usage=UsageInfo())
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)
    async def models(self) -> List[ModelInfo]:
        return []
    async def close(self) -> None: pass

class FakeSpeechProvider(SpeechToTextProvider):
    async def initialize(self) -> None: pass
    async def transcribe(self, request: AudioRequest) -> AudioResponse:
        return AudioResponse(text="mock transcription")
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)

class FakeSearchProvider(SearchProvider):
    async def initialize(self) -> None: pass
    async def search(self, request: SearchRequest) -> SearchResponse:
        return SearchResponse(results=["mock result"])
    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)
