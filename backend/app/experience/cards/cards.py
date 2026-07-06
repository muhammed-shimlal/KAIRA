from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class DashboardCard(BaseModel):
    type: str
    id: str
    title: Optional[str] = None

class TextCard(DashboardCard):
    type: str = "TextCard"
    text: str
    font_size: str = "medium"

class ImageCard(DashboardCard):
    type: str = "ImageCard"
    image_url: str
    alt_text: str

class WeatherCard(DashboardCard):
    type: str = "WeatherCard"
    temperature: float
    condition: str
    location: str
    icon_id: str

class NewsCard(DashboardCard):
    type: str = "NewsCard"
    headline: str
    source: str
    summary: Optional[str] = None

class WikipediaCard(DashboardCard):
    type: str = "WikipediaCard"
    title: str
    extract: str
    thumbnail_url: Optional[str] = None

class YouTubeCard(DashboardCard):
    type: str = "YouTubeCard"
    video_id: str
    title: str
    channel: str
    thumbnail_url: str

class MapCard(DashboardCard):
    type: str = "MapCard"
    latitude: float
    longitude: float
    zoom: int = 14
    markers: List[Dict[str, float]] = Field(default_factory=list)

class ComparisonCard(DashboardCard):
    type: str = "ComparisonCard"
    items: List[Dict[str, Any]]
    highlights: List[str] = Field(default_factory=list)

class ChartCard(DashboardCard):
    type: str = "ChartCard"
    chart_type: str
    data: Dict[str, Any]

class ReminderCard(DashboardCard):
    type: str = "ReminderCard"
    task: str
    due_time: str

class ClockCard(DashboardCard):
    type: str = "ClockCard"
    timezone: str
    time_format: str = "24h"

class StatusCard(DashboardCard):
    type: str = "StatusCard"
    status: str
    message: str
    is_error: bool = False
