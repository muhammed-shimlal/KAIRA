from enum import Enum
from pydantic import BaseModel
from typing import Optional

class LayoutType(str, Enum):
    WEATHER = "WeatherLayout"
    WIKIPEDIA = "WikipediaLayout"
    NEWS = "NewsLayout"
    YOUTUBE = "YouTubeLayout"
    CONVERSATION = "ConversationLayout"
    NAVIGATION = "NavigationLayout"
    CALCULATOR = "CalculatorLayout"
    COMPARISON = "ComparisonLayout"
    GENERAL_INFO = "GeneralInfoLayout"

class LayoutDefinition(BaseModel):
    layout_type: LayoutType
    description: str
    requires_full_screen: bool = False
