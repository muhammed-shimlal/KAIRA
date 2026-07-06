from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class AppConfig(BaseModel):
    name: str = Field(default="KAIRA")
    version: str = Field(default="0.1.0")

class RetryPolicyConfig(BaseModel):
    max_retries: int = Field(default=3)
    backoff_factor: float = Field(default=2.0)

class ProviderInstanceConfig(BaseModel):
    enabled: bool = Field(default=True)
    priority: str = Field(default="PRIMARY")

class CapabilityConfig(BaseModel):
    default: str = Field(default="default")
    health_interval_seconds: int = Field(default=60)
    timeout_seconds: int = Field(default=30)
    retry_policy: RetryPolicyConfig = Field(default_factory=RetryPolicyConfig)
    providers: Dict[str, ProviderInstanceConfig] = Field(default_factory=dict)

class ProviderConfig(BaseModel):
    ai: CapabilityConfig = Field(default_factory=CapabilityConfig)
    speech: CapabilityConfig = Field(default_factory=CapabilityConfig)
    search: CapabilityConfig = Field(default_factory=CapabilityConfig)
    weather: CapabilityConfig = Field(default_factory=CapabilityConfig)
    news: CapabilityConfig = Field(default_factory=CapabilityConfig)
    maps: CapabilityConfig = Field(default_factory=CapabilityConfig)

class VoiceConfig(BaseModel):
    language: str = Field(default="en-US")
    speed: float = Field(default=1.0)
    pitch: float = Field(default=1.0)

class UIConfig(BaseModel):
    theme: str = Field(default="dark")
    animations: bool = Field(default=True)

class SkillsConfig(BaseModel):
    enabled: List[str] = Field(default_factory=list)

class LoggingConfig(BaseModel):
    level: str = Field(default="INFO")
    file: str = Field(default="logs/kaira.log")

class SafetyConfig(BaseModel):
    content_filtering: bool = Field(default=True)
    strict_mode: bool = Field(default=False)

class ModelsConfig(BaseModel):
    active_model: str = Field(default="default")

class LanguagesConfig(BaseModel):
    primary: str = Field(default="en")
    supported: List[str] = Field(default_factory=lambda: ["en"])

class DashboardConfig(BaseModel):
    layout: str = Field(default="default")

class InternetConfig(BaseModel):
    search_enabled: bool = Field(default=True)
