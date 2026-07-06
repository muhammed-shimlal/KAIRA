from typing import Dict, Type, Any
import importlib
import pkgutil
from backend.app.providers.base.ai import AIProvider
from backend.app.providers.base.speech import SpeechToTextProvider, TextToSpeechProvider
from backend.app.providers.base.search import SearchProvider
from backend.app.providers.base.knowledge import KnowledgeProvider
from backend.app.providers.base.maps import MapsProvider
from backend.app.providers.base.media import MediaProvider
from backend.app.providers.exceptions import ProviderConfigurationError

class ProviderFactory:
    """Factory to instantiate registered providers."""

    _ai_registry: Dict[str, Type[AIProvider]] = {}
    _speech_registry: Dict[str, Type[Any]] = {}
    _translation_registry: Dict[str, Type[Any]] = {}
    
    _search_registry: Dict[str, Type[SearchProvider]] = {}
    _knowledge_registry: Dict[str, Type[KnowledgeProvider]] = {}
    _maps_registry: Dict[str, Type[MapsProvider]] = {}
    _media_registry: Dict[str, Type[MediaProvider]] = {}

    @classmethod
    def register(cls, name: str, adapter_class: Type[AIProvider]) -> None:
        cls._ai_registry[name] = adapter_class

    @classmethod
    def register_speech(cls, name: str, adapter_class: Type[Any]) -> None:
        cls._speech_registry[name] = adapter_class

    @classmethod
    def register_translation(cls, name: str, adapter_class: Type[Any]) -> None:
        cls._translation_registry[name] = adapter_class

    @classmethod
    def register_search(cls, name: str, adapter_class: Type[SearchProvider]) -> None:
        cls._search_registry[name] = adapter_class
        
    @classmethod
    def register_knowledge(cls, name: str, adapter_class: Type[KnowledgeProvider]) -> None:
        cls._knowledge_registry[name] = adapter_class

    @classmethod
    def register_maps(cls, name: str, adapter_class: Type[MapsProvider]) -> None:
        cls._maps_registry[name] = adapter_class

    @classmethod
    def register_media(cls, name: str, adapter_class: Type[MediaProvider]) -> None:
        cls._media_registry[name] = adapter_class

    @classmethod
    def create_ai(cls, name: str) -> AIProvider:
        if name not in cls._ai_registry:
            raise ProviderConfigurationError(f"AI Provider '{name}' is not registered.")
        return cls._ai_registry[name]()

    @classmethod
    def create_speech(cls, name: str) -> Any:
        if name not in cls._speech_registry:
            raise ProviderConfigurationError(f"Speech Provider '{name}' is not registered.")
        return cls._speech_registry[name]()

    @classmethod
    def create_translation(cls, name: str) -> Any:
        if name not in cls._translation_registry:
            raise ProviderConfigurationError(f"Translation Provider '{name}' is not registered.")
        return cls._translation_registry[name]()

    @classmethod
    def create_search(cls, name: str) -> SearchProvider:
        if name not in cls._search_registry:
            raise ProviderConfigurationError(f"Search Provider '{name}' is not registered.")
        return cls._search_registry[name]()

    @classmethod
    def create_knowledge(cls, name: str) -> KnowledgeProvider:
        if name not in cls._knowledge_registry:
            raise ProviderConfigurationError(f"Knowledge Provider '{name}' is not registered.")
        return cls._knowledge_registry[name]()

    @classmethod
    def create_maps(cls, name: str) -> MapsProvider:
        if name not in cls._maps_registry:
            raise ProviderConfigurationError(f"Maps Provider '{name}' is not registered.")
        return cls._maps_registry[name]()
        
    @classmethod
    def create_media(cls, name: str) -> MediaProvider:
        if name not in cls._media_registry:
            raise ProviderConfigurationError(f"Media Provider '{name}' is not registered.")
        return cls._media_registry[name]()

def discover_and_register(package_name: str, base_class: Type, register_func) -> None:
    """Dynamically discover modules and register providers that inherit from base_class."""
    try:
        package = importlib.import_module(package_name)
    except ImportError:
        return

    for _, module_name, _ in pkgutil.iter_modules(package.__path__):
        full_module_name = f"{package_name}.{module_name}"
        module = importlib.import_module(full_module_name)
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and issubclass(attr, base_class) and attr is not base_class:
                # The name should ideally come from a property or the class name.
                # Usually KAIRA uses lowercased name or an explicit NAME attribute.
                provider_name = getattr(attr, 'NAME', module_name.lower())
                register_func(provider_name, attr)

def register_all_providers():
    """Discover and register all providers across all categories."""
    discover_and_register("backend.app.providers.ai", AIProvider, ProviderFactory.register)
    # Stubs for speech/translation assuming they don't have a shared base class in this mock
    
    discover_and_register("backend.app.providers.search", SearchProvider, ProviderFactory.register_search)
    discover_and_register("backend.app.providers.knowledge", KnowledgeProvider, ProviderFactory.register_knowledge)
    discover_and_register("backend.app.providers.maps", MapsProvider, ProviderFactory.register_maps)
    discover_and_register("backend.app.providers.media", MediaProvider, ProviderFactory.register_media)
