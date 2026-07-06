from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional, List, Dict, Any

class AudioFormat(str, Enum):
    PCM16 = "pcm16"
    OPUS = "opus"
    MP3 = "mp3"
    WAV = "wav"

class DeviceStatus(str, Enum):
    CONNECTED = "Connected"
    DISCONNECTED = "Disconnected"
    LISTENING = "Listening"
    IDLE = "Idle"

class VoiceDevice(BaseModel):
    device_id: str
    device_name: str
    device_type: str = "Android"
    status: DeviceStatus = DeviceStatus.DISCONNECTED
    ip_address: str
    last_seen: float
    connected: bool
    sample_rate: int = 16000
    language: str = "en"
    battery_level: Optional[int] = None
    signal_strength: Optional[int] = None

class AudioChunk(BaseModel):
    sequence: int
    format: AudioFormat
    sample_rate: int
    data: bytes

class AudioMetadata(BaseModel):
    duration_ms: float
    sample_count: int
    channels: int = 1

class AudioBufferModel(BaseModel):
    buffer_id: str
    metadata: AudioMetadata

class AudioStream(BaseModel):
    stream_id: str
    device: VoiceDevice
    active: bool = True

class SpeechRequest(BaseModel):
    request_id: str
    audio: bytes
    language: str = "en"

class SpeechSegment(BaseModel):
    text: str
    confidence: float
    start_time: float
    end_time: float

class SpeechResponse(BaseModel):
    segments: List[SpeechSegment] = Field(default_factory=list)
    full_transcript: str

class AudioSession(BaseModel):
    session_id: str
    device: VoiceDevice
    stream: AudioStream

class ConversationSession(BaseModel):
    conversation_id: str
    audio_session: AudioSession
    start_time: float
    is_active: bool = True
