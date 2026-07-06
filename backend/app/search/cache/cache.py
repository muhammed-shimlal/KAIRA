import time
import hashlib
from typing import Optional, Dict
from backend.app.providers.models.search import SearchResponse

class SearchCache:
    """In-memory cache for search queries to avoid redundant API calls."""
    
    def __init__(self, ttl_seconds: int = 3600):
        self.ttl_seconds = ttl_seconds
        self._cache: Dict[str, dict] = {}

    def _generate_key(self, query: str, provider: str) -> str:
        s = f"{query.lower().strip()}_{provider}"
        return hashlib.md5(s.encode()).hexdigest()

    def get(self, query: str, provider: str) -> Optional[SearchResponse]:
        key = self._generate_key(query, provider)
        entry = self._cache.get(key)
        
        if not entry:
            return None
            
        if time.time() - entry['timestamp'] > self.ttl_seconds:
            del self._cache[key]
            return None
            
        return entry['response']

    def set(self, query: str, provider: str, response: SearchResponse) -> None:
        key = self._generate_key(query, provider)
        self._cache[key] = {
            'timestamp': time.time(),
            'response': response
        }

    def clear(self) -> None:
        self._cache.clear()

# Global cache instance
search_cache = SearchCache()
