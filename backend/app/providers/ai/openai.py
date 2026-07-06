from typing import List
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.models.ai import ChatRequest, ChatResponse
from backend.app.providers.models.common import ProviderHealth, ModelInfo
from backend.app.providers.models.metadata import ProviderMetadata

class OpenAIAdapter(AIProvider):
    """Adapter for OpenAI AI provider."""

    def metadata(self) -> ProviderMetadata:
        raise NotImplementedError()

    async def initialize(self) -> None:
        raise NotImplementedError()

    async def chat(self, request: ChatRequest) -> ChatResponse:
        raise NotImplementedError()

    async def stream_chat(self, request: ChatRequest):
        raise NotImplementedError()

    async def health(self) -> ProviderHealth:
        raise NotImplementedError()

    async def models(self) -> List[ModelInfo]:
        raise NotImplementedError()

    async def close(self) -> None:
        raise NotImplementedError()
