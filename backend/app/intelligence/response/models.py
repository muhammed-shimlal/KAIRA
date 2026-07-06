from pydantic import BaseModel
from enum import Enum

class ResponseType(str, Enum):
    VOICE = "Voice"
    IMAGE = "Image"
    VIDEO = "Video"
    DASHBOARD = "Dashboard"
    NOTIFICATION = "Notification"
    COMPARISON = "Comparison"
    DOCUMENT = "Document"
    MAP = "Map"
    CHART = "Chart"

class ResponseRequirement(BaseModel):
    response_type: ResponseType
    content_references: list[str]
