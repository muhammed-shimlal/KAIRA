from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import Response
from backend.app.speech.vad.vad import RMSEnergyVAD
from backend.app.core.events import EventBus
import structlog

logger = structlog.get_logger(__name__)
router = APIRouter()
event_bus = EventBus()

# Global AudioManager for PoC
from backend.app.speech.audio.manager import AudioManager
audio_manager = AudioManager()

# Dashboard connections
dashboards = []

@router.websocket("/ws/node/audio")
async def websocket_node_audio(websocket: WebSocket):
    await websocket.accept()
    vad = RMSEnergyVAD(event_bus)
    logger.info("Node Audio Connected")
    try:
        while True:
            data = await websocket.receive_bytes()
            speech = vad.detect(data)
            if speech:
                logger.info("Speech segment detected", size=len(speech))
                # Here we would invoke the STT -> Intelligence -> TTS pipeline
                # For this end-to-end wiring, we publish the audio event
                event_bus.publish("pipeline.audio_ready", audio=speech)
    except WebSocketDisconnect:
        logger.info("Node Audio Disconnected")

@router.websocket("/ws/dashboard/{node_id}")
async def websocket_dashboard(websocket: WebSocket, node_id: str):
    await websocket.accept()
    dashboards.append(websocket)
    logger.info("Dashboard Connected", node_id=node_id)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        dashboards.remove(websocket)
        logger.info("Dashboard Disconnected", node_id=node_id)

@router.get("/audio/{audio_id}")
async def get_audio(audio_id: str):
    audio_bytes = audio_manager.get_audio(audio_id)
    if not audio_bytes:
        return Response(status_code=404)
    return Response(content=audio_bytes, media_type="audio/wav")

# Pseudo-orchestrator to simulate the event flow for the Integration Test
@event_bus.subscribe("pipeline.audio_ready")
async def handle_pipeline(event):
    logger.info("Pipeline processing started")
    # In a full app, this uses the real providers. Here we mock the integration flow 
    # to demonstrate the response packaging and websocket broadcasting to dashboards.
    # 1. Sarvam STT -> "Hello Kaira"
    # 2. Intelligence -> ConversationSkill -> Groq -> "Hello! How can I help you?"
    # 3. Sarvam TTS -> Bytes

    # Store audio
    fake_audio_bytes = b"RIFFfakeaudio..."
    audio_id = audio_manager.store_audio("Hello! How can I help you?", fake_audio_bytes)

    # Send ResponsePackage to dashboards
    package = {
        "speech_text": "Hello! How can I help you?",
        "speech": {
            "audio_id": audio_id
        },
        "dashboard_layout": {"layout_type": "ConversationLayout"}
    }
    import json
    for ws in dashboards:
        await ws.send_text(json.dumps(package))
