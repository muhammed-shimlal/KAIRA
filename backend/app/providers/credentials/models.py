from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional, List, Dict
import time

class CredentialStatus(str, Enum):
    UNKNOWN = "Unknown"
    HEALTHY = "Healthy"
    BUSY = "Busy"
    COOLDOWN = "Cooldown"
    RATE_LIMITED = "RateLimited"
    DISABLED = "Disabled"
    INVALID = "Invalid"
    FAILED = "Failed"

class CredentialRotationStrategy(str, Enum):
    ROUND_ROBIN = "RoundRobin"
    LEAST_USED = "LeastUsed"
    LOWEST_TOKEN_USAGE = "LowestTokenUsage"
    FASTEST = "Fastest"
    RANDOM = "Random"
    ADAPTIVE = "Adaptive"
    PRIORITY = "Priority"

class CredentialUsage(BaseModel):
    requests: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0

class CredentialStatistics(BaseModel):
    last_used: float = 0.0
    last_success: float = 0.0
    last_failure: float = 0.0
    failure_count: int = 0
    success_count: int = 0
    average_latency_ms: float = 0.0
    health_score: float = 100.0
    usage: CredentialUsage = Field(default_factory=CredentialUsage)

class CredentialCooldown(BaseModel):
    cooldown_until: float = 0.0
    reason: str = ""

class CredentialHealth(BaseModel):
    status: CredentialStatus = CredentialStatus.UNKNOWN
    statistics: CredentialStatistics = Field(default_factory=CredentialStatistics)
    cooldown: CredentialCooldown = Field(default_factory=CredentialCooldown)

class Credential(BaseModel):
    id: str
    provider: str
    display_name: str
    environment_variable: str
    api_key: str
    priority: int = 1
    health: CredentialHealth = Field(default_factory=CredentialHealth)

class CredentialPoolModel(BaseModel):
    provider: str
    credentials: List[Credential] = Field(default_factory=list)
    strategy: CredentialRotationStrategy = CredentialRotationStrategy.ADAPTIVE

class CredentialSelectionResult(BaseModel):
    credential: Optional[Credential] = None
    exhausted: bool = False
    error: Optional[str] = None
