import uuid
import hashlib
from typing import Dict, Optional

class AudioManager:
    """Stores and caches TTS audio files/bytes."""
    def __init__(self):
        self._cache_by_text: Dict[str, str] = {}
        self._audio_store: Dict[str, bytes] = {}

    def generate_audio_id(self, text: str) -> str:
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    def get_cached_audio_id(self, text: str) -> Optional[str]:
        return self._cache_by_text.get(text)

    def store_audio(self, text: str, audio_bytes: bytes) -> str:
        audio_id = self.generate_audio_id(text)
        self._cache_by_text[text] = audio_id
        self._audio_store[audio_id] = audio_bytes
        return audio_id

    def get_audio(self, audio_id: str) -> Optional[bytes]:
        return self._audio_store.get(audio_id)
