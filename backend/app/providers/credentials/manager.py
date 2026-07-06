from typing import Dict, Optional, Tuple
from backend.app.providers.credentials.loader import CredentialLoader
from backend.app.providers.credentials.pool import CredentialPool
from backend.app.providers.credentials.exceptions import PoolExhaustedException
from backend.app.core.events import EventBus
from backend.app.providers.credentials.events import CredentialEvents
import time

class CredentialManager:
    """Central orchestrator for all credentials across all providers."""

    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.pools: Dict[str, CredentialPool] = {}

    def load(self) -> None:
        self.pools = CredentialLoader.load_pools_from_env()

    async def acquire(self, provider: str) -> Tuple[str, str]:
        """
        Returns (credential_id, api_key).
        Throws PoolExhaustedException if 0 healthy credentials remain.
        """
        if provider not in self.pools:
            raise PoolExhaustedException(f"No credentials configured for {provider}")

        pool = self.pools[provider]
        entity = pool.select_adaptive()

        if not entity:
            self.event_bus.publish(CredentialEvents.POOL_EXHAUSTED, provider=provider)
            raise PoolExhaustedException(f"Pool exhausted for {provider}. All credentials failing or rate-limited.")

        api_key = await entity.acquire()
        self.event_bus.publish(CredentialEvents.CREDENTIAL_SELECTED, provider=provider, credential_id=entity.model.id)
        return entity.model.id, api_key

    async def report_success(self, provider: str, credential_id: str, latency_ms: float, tokens: int = 0) -> None:
        if provider in self.pools:
            for entity in self.pools[provider].entities:
                if entity.model.id == credential_id:
                    await entity.release_success(latency_ms, prompt_tokens=tokens, completion_tokens=0)
                    break

    async def report_failure(self, provider: str, credential_id: str, status_code: int) -> None:
        if provider in self.pools:
            for entity in self.pools[provider].entities:
                if entity.model.id == credential_id:
                    await entity.release_failure(status_code)
                    self.event_bus.publish(
                        CredentialEvents.CREDENTIAL_FAILED, 
                        provider=provider, 
                        credential_id=credential_id, 
                        status_code=status_code
                    )
                    break
