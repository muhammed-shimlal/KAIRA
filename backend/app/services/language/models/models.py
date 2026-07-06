from pydantic import BaseModel
from typing import Optional

class LanguageResult(BaseModel):
    confidence: float
    primary_language: str
    secondary_language: Optional[str] = None
    mixed_language: bool = False
