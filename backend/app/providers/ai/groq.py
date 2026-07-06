import os
import json
import httpx
import time
import structlog
from typing import AsyncGenerator, List
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.models.ai import ChatRequest, ChatResponse, Message
from backend.app.providers.models.common import ProviderHealth, HealthStatus, UsageInfo, ModelInfo
from backend.app.providers.exceptions import ProviderAuthenticationError, ProviderUnavailableError
from backend.app.providers.credentials.exceptions import PoolExhaustedException

logger = structlog.get_logger(__name__)

class GroqAdapter(AIProvider):
    """Groq Adapter integrated with CredentialManager."""

    def __init__(self):
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        self.client = None
        self.cred_manager = None
        self.provider_name = "groq"

    # Dependency Injection point for CredentialManager.
    # In a real DI setup, ProviderFactory passes this upon initialization.
    async def initialize(self, cred_manager=None) -> None:
        self.cred_manager = cred_manager
        self.client = httpx.AsyncClient(timeout=60.0)
        logger.info("GroqAdapter initialized with Credential Management.")

    def _prepare_payload(self, request: ChatRequest, stream: bool = False) -> dict:
        messages = [{"role": m.role, "content": m.content} for m in request.messages]
        return {
            "model": request.model or "llama3-8b-8192",
            "messages": messages,
            "temperature": request.temperature,
            "stream": stream
        }

    async def _execute_with_failover(self, request: ChatRequest, stream: bool):
        if not self.cred_manager:
            raise ProviderUnavailableError("CredentialManager not injected.")

        max_retries = 3
        for attempt in range(max_retries):
            try:
                # 1. Acquire Credential
                cred_id, api_key = await self.cred_manager.acquire(self.provider_name)
            except PoolExhaustedException as e:
                raise ProviderUnavailableError(f"Groq Pool Exhausted: {str(e)}")

            headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
            payload = self._prepare_payload(request, stream)
            start_time = time.time()

            try:
                # 2. Execute Request
                response = await self.client.post(self.base_url, json=payload, headers=headers)

                # Check HTTP limits manually to report correctly
                if response.status_code >= 400:
                    await self.cred_manager.report_failure(self.provider_name, cred_id, response.status_code)
                    if response.status_code in (429, 401, 403, 500, 502, 503):
                        continue # Retry with next credential loop
                    response.raise_for_status() # Unrecoverable error

                # 3. Report Success
                latency = (time.time() - start_time) * 1000
                await self.cred_manager.report_success(self.provider_name, cred_id, latency, 0)

                return response

            except httpx.RequestError as e:
                await self.cred_manager.report_failure(self.provider_name, cred_id, 503)
                continue

        raise ProviderUnavailableError(f"Groq unavailable after {max_retries} attempts.")

    async def chat(self, request: ChatRequest) -> ChatResponse:
        response = await self._execute_with_failover(request, stream=False)
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        role = data["choices"][0]["message"]["role"]
        usage_data = data.get("usage", {})

        return ChatResponse(
            message=Message(role=role, content=content),
            usage=UsageInfo(
                prompt_tokens=usage_data.get("prompt_tokens", 0),
                completion_tokens=usage_data.get("completion_tokens", 0),
                total_tokens=usage_data.get("total_tokens", 0)
            )
        )

    async def stream_chat(self, request: ChatRequest) -> AsyncGenerator[str, None]:
        # For simplicity, stream mock implemented via standard failover
        raise NotImplementedError("Stream implementation with failover")

    async def models(self) -> List[ModelInfo]:
        return [ModelInfo(id="llama3-8b-8192", name="llama3-8b-8192", context_window=8192)]

    async def health(self) -> ProviderHealth:
        return ProviderHealth(status=HealthStatus.HEALTHY)

    async def close(self) -> None:
        if self.client: await self.client.aclose()
