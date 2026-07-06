from pydantic import BaseModel, Field
from typing import Any, Optional, Dict

class SuccessResponse(BaseModel):
    status: str = Field(default="success")
    data: Optional[Dict[str, Any]] = None

class ErrorResponse(BaseModel):
    status: str = Field(default="error")
    message: str
    code: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    version: str
    uptime: float
    environment: str
    application: str
