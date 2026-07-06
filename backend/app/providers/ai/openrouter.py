import os
import json
import httpx
import structlog
from typing import AsyncGenerator, List
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.models.ai import ChatRequest, ChatResponse, Message
from backend.app.providers.models.common import ProviderHealth, HealthStatus, UsageInfo, ModelInfo
from backend.app.providers.exceptions import ProviderAuthenticationError, ProviderUnavailableError

logger = structlog.get_logger(__name__)

class OpenRouterAdapter(AIProvider):
    """Adapter for OpenRouter."""

    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.client = None

    async def initialize(self) -> None:
        if not self.api_key:
            raise ProviderAuthenticationError("OPENROUTER_API_KEY is not set.")
        self.client = httpx.AsyncClient(
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            timeout=60.0
        )
        logger.info("OpenRouterAdapter initialized.")

    def _prepare_payload(self, request: ChatRequest, stream: bool = False) -> dict:
        messages = [{"role": m.role, "content": m.content} for m in request.messages]
        payload = {
            "model": request.model or "meta-llama/llama-3-8b-instruct",
            "messages": messages,
            "temperature": request.temperature,
            "stream": stream
        }
        return payload

    async def chat(self, request: ChatRequest) -> ChatResponse:
        if not self.client:
            raise ProviderUnavailableError("OpenRouterAdapter not initialized.")

        payload = self._prepare_payload(request, stream=False)
        try:
            response = await self.client.post(self.base_url, json=payload)
            response.raise_for_status()
            data = response.json()

            content = data["choices"][0]["message"]["content"]
            role = data["choices"][0]["message"]["role"]
            usage_data = data.get("usage", {})

            usage = UsageInfo(
                prompt_tokens=usage_data.get("prompt_tokens", 0),
                completion_tokens=usage_data.get("completion_tokens", 0),
                total_tokens=usage_data.get("total_tokens", 0)
            )

            return ChatResponse(
                message=Message(role=role, content=content),
                usage=usage
            )
        except Exception as e:
            logger.error("OpenRouterAdapter chat error", error=str(e))
            raise ProviderUnavailableError(f"Failed to communicate with OpenRouter: {str(e)}")

    async def stream_chat(self, request: ChatRequest) -> AsyncGenerator[str, None]:
        if not self.client:
            raise ProviderUnavailableError("OpenRouterAdapter not initialized.")

        payload = self._prepare_payload(request, stream=True)
        try:
            async with self.client.stream("POST", self.base_url, json=payload) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if line.startswith("data: ") and line != "data: [DONE]":
                        try:
                            data = json.loads(line[6:])
                            chunk = data["choices"][0].get("delta", {}).get("content", "")
                            if chunk:
                                yield chunk
                        except:
                            continue
        except Exception as e:
            logger.error("OpenRouterAdapter stream error", error=str(e))
            raise ProviderUnavailableError(f"Streaming failed for OpenRouter: {str(e)}")

    async def models(self) -> List[ModelInfo]:
        return [ModelInfo(id="meta-llama/llama-3-8b-instruct", name="meta-llama/llama-3-8b-instruct", context_window=8192)]

    async def health(self) -> ProviderHealth:
        if self.client:
            return ProviderHealth(status=HealthStatus.HEALTHY, details="Initialized")
        return ProviderHealth(status=HealthStatus.UNAVAILABLE, details="Not initialized")

    async def close(self) -> None:
        if self.client:
            await self.client.aclose()
