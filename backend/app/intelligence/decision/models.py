from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

class SafetyStatus(str, Enum):
    ALLOWED = "Allowed"
    BLOCKED = "Blocked"
    NEEDS_REVIEW = "Needs Review"
    FAMILY_SAFE = "Family Safe"
    EDUCATIONAL_EXCEPTION = "Educational Exception"

class InternetRequired(str, Enum):
    REQUIRED = "Required"
    LOCAL_KNOWLEDGE = "Local Knowledge"
    CACHED_DATA = "Cached Data"
    PROVIDER_SEARCH = "Provider Search"
    WIKIPEDIA = "Wikipedia"
    YOUTUBE = "YouTube"
    FUTURE_LOCAL_AI = "Future Local AI"

class ProviderSelection(BaseModel):
    provider_name: str
    priority: str

class ModelSelection(BaseModel):
    model_name: str

class SkillSelection(BaseModel):
    skill_name: str
    parameters: dict

class LanguageDecision(BaseModel):
    input_language: str
    output_language: str

class InternetDecision(BaseModel):
    status: InternetRequired
    reason: str

class SafetyDecision(BaseModel):
    status: SafetyStatus
    reason: str

class ExperienceDecision(BaseModel):
    response_type: str

class DecisionResult(BaseModel):
    provider: ProviderSelection
    model: ModelSelection
    skill: Optional[SkillSelection] = None
    language: LanguageDecision
    internet: InternetDecision
    safety: SafetyDecision
    experience: ExperienceDecision
