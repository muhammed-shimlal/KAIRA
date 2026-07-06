from pydantic import BaseModel, Field
from enum import Enum
from typing import Dict, Any, List, Optional

class SkillCategory(str, Enum):
    CONVERSATION = "Conversation"
    KNOWLEDGE = "Knowledge"
    SEARCH = "Search"
    MEDIA = "Media"
    PRODUCTIVITY = "Productivity"
    UTILITY = "Utility"
    SYSTEM = "System"
    ENTERTAINMENT = "Entertainment"
    HOME = "Home"
    INTERNET = "Internet"

class SkillStatus(str, Enum):
    SUCCESS = "Success"
    FAILURE = "Failure"
    PARTIAL = "Partial"
    DEFERRED = "Deferred"

class SkillMetadata(BaseModel):
    id: str
    name: str
    description: str
    version: str
    category: SkillCategory
    capabilities: List[str] = Field(default_factory=list)

class SkillOutput(BaseModel):
    data: Dict[str, Any] = Field(default_factory=dict)
    text_response: Optional[str] = None
    media_url: Optional[str] = None

class SkillExecutionMetrics(BaseModel):
    execution_time_ms: float = 0.0
    api_calls_made: int = 0
    tokens_used: int = 0

class SkillResult(BaseModel):
    status: SkillStatus
    output: SkillOutput
    metrics: SkillExecutionMetrics = Field(default_factory=SkillExecutionMetrics)
    error_message: Optional[str] = None
