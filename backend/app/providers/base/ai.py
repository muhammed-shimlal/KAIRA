from abc import ABC, abstractmethod
from typing import List, AsyncGenerator
from backend.app.providers.models.ai import ChatRequest, ChatResponse
from backend.app.providers.models.common import ProviderHealth, ModelInfo
from backend.app.providers.models.metadata import ProviderMetadata

class AIProvider(ABC):
    """Base interface for all AI LLM providers."""

    @abstractmethod
    def metadata(self) -> ProviderMetadata:
        """Returns the static metadata and capabilities of the provider."""
        pass

    @abstractmethod
    async def initialize(self) -> None:
        """Initialize the provider connection and authenticate."""
        pass

    @abstractmethod
    async def chat(self, request: ChatRequest) -> ChatResponse:
        """Send a standard chat request to the LLM."""
        pass

    @abstractmethod
    async def stream_chat(self, request: ChatRequest): # Returns AsyncGenerator
        """Stream a chat response from the LLM."""
        pass

    @abstractmethod
    async def health(self) -> ProviderHealth:
        """Check the health status of the provider."""
        pass

    @abstractmethod
    async def models(self) -> List[ModelInfo]:
        """List available models for this provider."""
        pass

    @abstractmethod
    async def close(self) -> None:
        """Close any open connections and cleanup."""
        pass
