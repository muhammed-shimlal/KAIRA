from pydantic import BaseModel
from enum import Enum
from typing import List, Optional

class Capability(str, Enum):
    CHAT = "CHAT"
    VISION = "VISION"
    IMAGE_GENERATION = "IMAGE_GENERATION"
    SPEECH_TO_TEXT = "SPEECH_TO_TEXT"
    TEXT_TO_SPEECH = "TEXT_TO_SPEECH"
    SEARCH = "SEARCH"
    WEATHER = "WEATHER"
    NEWS = "NEWS"
    MAPS = "MAPS"
    REASONING = "REASONING"
    FUNCTION_CALLING = "FUNCTION_CALLING"
    STREAMING = "STREAMING"

class Priority(str, Enum):
    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"
    FALLBACK = "FALLBACK"
    DISABLED = "DISABLED"

class RateLimitInfo(BaseModel):
    requests_per_minute: int
    tokens_per_minute: int
    remaining_requests: int
    remaining_tokens: int
    reset_time: float

class PricingInfo(BaseModel):
    input_cost: float
    output_cost: float
    currency: str
    billing_model: str

class ProviderMetadata(BaseModel):
    name: str
    vendor: str
    provider_type: str
    supported_models: List[str]
    supports_streaming: bool
    supports_images: bool
    supports_tools: bool
    supports_function_calling: bool
    supports_vision: bool
    supports_audio: bool
    supports_reasoning: bool
    api_version: str
    capabilities: List[Capability]
    priority: Priority = Priority.PRIMARY
