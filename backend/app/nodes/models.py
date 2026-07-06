from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
import time

class NodeCapability(str, Enum):
    MICROPHONE = "MICROPHONE"
    BATTERY = "BATTERY"
    NETWORK = "NETWORK"
    DISPLAY = "DISPLAY"
    SPEAKER = "SPEAKER"
    CAMERA = "CAMERA"
    BLUETOOTH = "BLUETOOTH"
    LOCATION = "LOCATION"
    SENSORS = "SENSORS"
    ROOT = "ROOT"

class NodeIdentity(BaseModel):
    uuid: str
    name: str
    room: str
    model: str
    manufacturer: str
    android_version: int
    app_version: str
    capabilities: List[NodeCapability] = Field(default_factory=list)

class NodeHeartbeat(BaseModel):
    battery_level: float
    is_charging: bool
    wifi_strength: int
    cpu_usage: float = 0.0
    ram_usage: float = 0.0
    temperature: float = 0.0
    microphone_active: bool
    uptime: int

class ConnectedNode(BaseModel):
    identity: NodeIdentity
    last_heartbeat: Optional[NodeHeartbeat] = None
    last_seen: float = 0.0
    is_active: bool = False

    def update_heartbeat(self, heartbeat: NodeHeartbeat) -> None:
        self.last_heartbeat = heartbeat
        self.last_seen = time.time()
        self.is_active = True
