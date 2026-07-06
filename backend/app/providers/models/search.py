from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class SearchResult(BaseModel):
    provider: str = "unknown"
    title: str = ""
    snippet: str = ""
    url: str = ""
    display_url: Optional[str] = None
    favicon: Optional[str] = None
    thumbnail: Optional[str] = None
    author: Optional[str] = None
    published_date: Optional[str] = None
    language: Optional[str] = None
    region: Optional[str] = None
    content_type: str = "text/html"
    confidence: float = 1.0
    score: float = 0.0
    latency: float = 0.0
    cost: float = 0.0
    safe: bool = True
    license: Optional[str] = None

class SearchRequest(BaseModel):
    query: str
    limit: int = 5
    capabilities: List[str] = Field(default_factory=list)

class SearchResponse(BaseModel):
    provider: str = "merged"
    query: str
    summary: Optional[str] = None
    answer: Optional[str] = None
    results: List[SearchResult] = Field(default_factory=list)
    sources: List[str] = Field(default_factory=list)
    images: List[str] = Field(default_factory=list)
    videos: List[str] = Field(default_factory=list)
    coordinates: Optional[Dict[str, float]] = None
    confidence: float = 1.0
    latency: float = 0.0
    token_usage: int = 0
    cost: float = 0.0
