from backend.app.speech.stt.stt import SpeechRecognizer
from backend.app.speech.models.models import SpeechRequest, SpeechResponse, SpeechSegment
from backend.app.speech.tts.tts import SpeechSynthesizer

class FakeSpeechRecognizer(SpeechRecognizer):
    async def initialize(self) -> None: pass
    async def transcribe(self, request: SpeechRequest) -> SpeechResponse:
        return SpeechResponse(
            segments=[SpeechSegment(text="mock speech", confidence=0.99, start_time=0.0, end_time=1.0)],
            full_transcript="mock speech"
        )
    async def stream_transcribe(self, request: SpeechRequest):
        yield "mock speech"
    async def shutdown(self) -> None: pass

class FakeSpeechSynthesizer(SpeechSynthesizer):
    async def initialize(self) -> None: pass
    async def synthesize(self, text: str) -> bytes: return b"mock_audio_data"
    async def stream_synthesize(self, text: str): yield b"mock_audio_data"
    async def shutdown(self) -> None: pass
