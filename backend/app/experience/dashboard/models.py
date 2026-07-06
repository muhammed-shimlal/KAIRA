from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum

class Theme(str, Enum):
    LIGHT = "Light"
    DARK = "Dark"
    AUTO = "Auto"

class AnimationType(str, Enum):
    FADE = "Fade"
    SLIDE = "Slide"
    ZOOM = "Zoom"
    NONE = "None"

class LayoutGrid(BaseModel):
    columns: int = 12
    gap: int = 16

class DashboardColumn(BaseModel):
    span: int
    widgets: List[Any] = Field(default_factory=list)

class DashboardRow(BaseModel):
    columns: List[DashboardColumn] = Field(default_factory=list)
    alignment: str = "start"

class DashboardSection(BaseModel):
    id: str
    title: Optional[str] = None
    rows: List[DashboardRow] = Field(default_factory=list)

class DashboardStructure(BaseModel):
    sections: List[DashboardSection] = Field(default_factory=list)
    grid: LayoutGrid = Field(default_factory=LayoutGrid)
    theme: Theme = Theme.DARK
    accent_color: Optional[str] = None
    animation: AnimationType = AnimationType.FADE
