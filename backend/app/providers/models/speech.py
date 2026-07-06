from pydantic import BaseModel
from typing import Optional

class AudioRequest(BaseModel):
    text: Optional[str] = None
    audio_data: Optional[bytes] = None
    language: str = "en"

class AudioResponse(BaseModel):
    text: Optional[str] = None
    audio_data: Optional[bytes] = None
