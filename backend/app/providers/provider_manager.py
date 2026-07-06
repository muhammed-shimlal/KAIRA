from typing import Optional, List
from backend.app.providers.registry import ProviderRegistry
from backend.app.providers.factory import ProviderFactory, register_all_providers
from backend.app.config.manager import ConfigManager
from backend.app.core.events import EventBus
from backend.app.providers.events import ProviderEvents

class ProviderManager:
    def __init__(self, registry: ProviderRegistry, config: ConfigManager, event_bus: EventBus):
        self.registry = registry
        self.config = config
        self.event_bus = event_bus

        register_all_providers()

    async def initialize_providers(self) -> None:
        # We will loop over categories in config: ai, search, knowledge, maps, media
        categories = {
            "ai": ProviderFactory.create_ai,
            "search": ProviderFactory.create_search,
            "knowledge": ProviderFactory.create_knowledge,
            "maps": ProviderFactory.create_maps,
            "media": ProviderFactory.create_media
        }
        
        for category, create_func in categories.items():
            category_config = getattr(self.config.get_providers(), category, None)
            if not category_config:
                continue
                
            for provider_name, instance_config in category_config.providers.items():
                if instance_config.get("enabled", False):
                    try:
                        provider = create_func(provider_name)
                        await provider.initialize()
                        self.registry.register(f"{category}.{provider_name}", provider)
                        self.event_bus.publish(ProviderEvents.INITIALIZED, provider_name=provider_name)
                    except Exception as e:
                        self.event_bus.publish(ProviderEvents.UNAVAILABLE, provider_name=provider_name, error=str(e))

    def get_provider_by_capability(self, capability: str) -> Optional[Any]:
        """
        Routes the request to the highest priority provider that advertises the given capability.
        """
        best_provider = None
        highest_priority = -1
        
        # Priorities mapping
        priority_map = {"PRIMARY": 100, "SECONDARY": 50, "FALLBACK": 10, "DISABLED": -1}
        
        for key in self.registry.list():
            provider = self.registry.get(key)
            if hasattr(provider, 'capabilities') and capability in provider.capabilities():
                # Extract provider name and category
                category, name = key.split('.')
                
                # Fetch its priority from config
                cat_config = getattr(self.config.get_providers(), category, None)
                if cat_config:
                    prov_config = cat_config.providers.get(name, {})
                    p_str = str(prov_config.get("priority", "FALLBACK")).upper()
                    p_val = priority_map.get(p_str, 0)
                    
                    if p_val > highest_priority:
                        highest_priority = p_val
                        best_provider = provider
                        
        return best_provider

    async def shutdown_providers(self) -> None:
        for cap in self.registry.list():
            prov = self.registry.get(cap)
            if hasattr(prov, 'close'):
                await prov.close()
            elif hasattr(prov, 'shutdown'):
                await prov.shutdown()
