from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional, Dict, Any

class IntentCategory(str, Enum):
    GENERAL_CONVERSATION = "General Conversation"
    QUESTION = "Question"
    COMMAND = "Command"
    REMINDER = "Reminder"
    WEATHER = "Weather"
    NEWS = "News"
    YOUTUBE = "YouTube"
    WIKIPEDIA = "Wikipedia"
    SEARCH = "Search"
    CALCULATOR = "Calculator"
    TRANSLATION = "Translation"
    SHOPPING = "Shopping"
    SYSTEM_CONTROL = "System Control"
    UNKNOWN = "Unknown"

class IntentConfidence(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class Intent(BaseModel):
    category: IntentCategory
    confidence: IntentConfidence
    score: float = Field(ge=0.0, le=1.0)
    parameters: Dict[str, Any] = Field(default_factory=dict)

class IntentResult(BaseModel):
    primary_intent: Intent
    secondary_intents: list[Intent] = Field(default_factory=list)
