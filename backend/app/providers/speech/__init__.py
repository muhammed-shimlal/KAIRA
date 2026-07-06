from backend.app.providers.factory import ProviderFactory
from backend.app.providers.speech.sarvam import SarvamSpeechProvider

def register_speech_adapters() -> None:
    ProviderFactory.register_speech("sarvam", SarvamSpeechProvider)
