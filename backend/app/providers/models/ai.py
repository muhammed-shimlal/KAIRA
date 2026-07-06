from pydantic import BaseModel
from typing import List, Optional
from backend.app.providers.models.common import UsageInfo

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]
    model: Optional[str] = None
    temperature: float = 0.7

class ChatResponse(BaseModel):
    message: Message
    usage: UsageInfo
