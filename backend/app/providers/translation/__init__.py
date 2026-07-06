from backend.app.providers.factory import ProviderFactory
from backend.app.providers.translation.sarvam import SarvamTranslationProvider

def register_translation_adapters() -> None:
    ProviderFactory.register_translation("sarvam", SarvamTranslationProvider)
