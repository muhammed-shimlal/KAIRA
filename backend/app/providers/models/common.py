from pydantic import BaseModel
from enum import Enum

class HealthStatus(str, Enum):
    HEALTHY = "Healthy"
    UNAVAILABLE = "Unavailable"
    DEGRADED = "Degraded"
    UNKNOWN = "Unknown"

class ProviderHealth(BaseModel):
    status: HealthStatus
    details: str = ""
    latency_ms: float = 0.0

class ModelInfo(BaseModel):
    id: str
    name: str
    context_window: int = 0
    provider: str = ""
    model_id: str = ""
    display_name: str = ""
    max_output_tokens: int = 0
    supports_streaming: bool = False
    supports_tools: bool = False
    supports_vision: bool = False
    supports_reasoning: bool = False
    supports_json: bool = False
    supports_images: bool = False
    supports_audio: bool = False
    input_price: float = 0.0
    output_price: float = 0.0
    priority: int = 0
    enabled: bool = True

class UsageInfo(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
