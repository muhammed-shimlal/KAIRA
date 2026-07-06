import pytest
from unittest.mock import AsyncMock, patch
from backend.app.providers.provider_manager import ProviderManager
from backend.app.providers.registry import ProviderRegistry
from backend.app.config.manager import ConfigManager
from backend.app.core.events import EventBus

@pytest.mark.asyncio
async def test_capability_routing():
    registry = ProviderRegistry()
    config = ConfigManager("d:/KAIRA/config/providers.json")
    event_bus = EventBus()
    
    manager = ProviderManager(registry, config, event_bus)
    await manager.initialize_providers()
    
    # Test mapping
    provider_video = manager.get_provider_by_capability("VIDEO_SEARCH")
    assert provider_video is not None
    assert provider_video.NAME == "youtube"
    
    provider_maps = manager.get_provider_by_capability("GEOCODING")
    assert provider_maps is not None
    assert provider_maps.NAME == "googlemaps"
    
    provider_encyclopedia = manager.get_provider_by_capability("ENCYCLOPEDIA")
    assert provider_encyclopedia is not None
    assert provider_encyclopedia.NAME == "wikipedia"
    
    provider_web = manager.get_provider_by_capability("WEB_SEARCH")
    assert provider_web is not None
    assert provider_web.NAME in ["google", "tavily"]
