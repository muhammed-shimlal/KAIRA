import pytest
import asyncio
from fastapi.testclient import TestClient
from backend.app.main import app

def test_full_pipeline_websocket():
    client = TestClient(app)

    # 1. Connect Dashboard
    with client.websocket_connect("/ws/dashboard/tv1") as dashboard_ws:

        # 2. Connect Node and stream PCM
        with client.websocket_connect("/ws/node/audio") as node_ws:
            # Send chunks to trigger RMS
            node_ws.send_bytes(b"\xFF" * 1280) # loud audio
            node_ws.send_bytes(b"\x00" * 128000) # silence to trigger end

            # 3. Dashboard should receive the response package
            data = dashboard_ws.receive_json()

            assert "speech_text" in data
            assert data["speech"]["audio_id"] is not None

            # 4. TV downloads audio
            audio_resp = client.get(f"/audio/{data['speech']['audio_id']}")
            assert audio_resp.status_code == 200
            assert audio_resp.content == b"RIFFfakeaudio..."
