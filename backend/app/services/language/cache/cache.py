from typing import Optional, Dict

class TranslationCache:
    """In-memory cache for translations to reduce API calls."""

    def __init__(self):
        self._cache: Dict[str, str] = {}

    def _generate_key(self, text: str, source: str, target: str) -> str:
        return f"{source}:{target}:{hash(text)}"

    def get(self, text: str, source: str, target: str) -> Optional[str]:
        return self._cache.get(self._generate_key(text, source, target))

    def set(self, text: str, source: str, target: str, translated: str) -> None:
        self._cache[self._generate_key(text, source, target)] = translated
