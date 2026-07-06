from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from backend.app.experience.cards.cards import DashboardCard
from backend.app.experience.dashboard.models import DashboardStructure
from backend.app.experience.layouts.layouts import LayoutDefinition

class Notification(BaseModel):
    title: str
    message: str
    urgency: str = "normal"

class Action(BaseModel):
    action_id: str
    label: str
    payload: Dict[str, Any] = Field(default_factory=dict)

class ResponsePackage(BaseModel):
    """
    The single, unified object sent to all KAIRA frontends (TV, Android, Web).
    """
    request_id: str
    session_id: str
    device_id: str
    timestamp: float
    language: str
    safety_status: str

    speech_text: Optional[str] = None
    speech_audio_reference: Optional[str] = None

    dashboard_layout: Optional[LayoutDefinition] = None
    dashboard_structure: Optional[DashboardStructure] = None
    dashboard_cards: List[DashboardCard] = Field(default_factory=list)

    images: List[str] = Field(default_factory=list)
    videos: List[str] = Field(default_factory=list)
    maps: List[Dict[str, Any]] = Field(default_factory=list)
    charts: List[Dict[str, Any]] = Field(default_factory=list)
    tables: List[Dict[str, Any]] = Field(default_factory=list)

    notifications: List[Notification] = Field(default_factory=list)
    actions: List[Action] = Field(default_factory=list)

    metadata: Dict[str, Any] = Field(default_factory=dict)
