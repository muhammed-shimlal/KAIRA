from typing import Dict, Any, List
from backend.app.core.exceptions import ProviderError

class ProviderRegistry:
    """Generic registry for active service providers."""
    def __init__(self):
        self._providers: Dict[str, Any] = {}

    def register(self, capability: str, provider: Any) -> None:
        if capability in self._providers:
            raise ProviderError(f"Provider for capability '{capability}' already registered.")
        self._providers[capability] = provider

    def unregister(self, capability: str) -> None:
        if capability in self._providers:
            del self._providers[capability]

    def get(self, capability: str) -> Any:
        if capability not in self._providers:
            raise ProviderError(f"No provider registered for capability '{capability}'.")
        return self._providers[capability]

    def exists(self, capability: str) -> bool:
        return capability in self._providers

    def list(self) -> List[str]:
        return list(self._providers.keys())

    async def health(self) -> Dict[str, Any]:
        results = {}
        for cap, prov in self._providers.items():
            if hasattr(prov, 'health'):
                results[cap] = await prov.health()
        return results
