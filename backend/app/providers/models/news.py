from pydantic import BaseModel
from typing import List

class NewsRequest(BaseModel):
    topic: str
    limit: int = 5

class NewsResponse(BaseModel):
    headlines: List[str]
