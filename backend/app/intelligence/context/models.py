from pydantic import BaseModel, Field
from typing import Dict, Any

class RequestContext(BaseModel):
    request_id: str
    timestamp: float
    user_input: str

class SessionContext(BaseModel):
    session_id: str
    active_skills: list[str] = Field(default_factory=list)

class ConversationContext(BaseModel):
    history: list[Dict[str, Any]] = Field(default_factory=list)
