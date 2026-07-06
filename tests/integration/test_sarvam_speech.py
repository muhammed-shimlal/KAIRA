import pytest
import os
import respx
import httpx
from backend.app.providers.speech.sarvam import SarvamSpeechProvider
from backend.app.providers.models.speech import AudioRequest
from backend.app.speech.exceptions import RecognitionException, SynthesisException

@pytest.mark.asyncio
async def test_sarvam_transcribe_success():
    os.environ["SARVAM_API_KEY"] = "test_key"
    provider = SarvamSpeechProvider()
    await provider.initialize()

    with respx.mock:
        respx.post("https://api.sarvam.ai/speech-to-text").mock(
            return_value=httpx.Response(200, json={"transcript": "hello world"})
        )

        request = AudioRequest(audio_data=b"dummy_wav_data", language="en-IN")
        response = await provider.transcribe(request)

        assert response.text == "hello world"

    await provider.shutdown()

@pytest.mark.asyncio
async def test_sarvam_synthesize_success():
    os.environ["SARVAM_API_KEY"] = "test_key"
    provider = SarvamSpeechProvider()
    await provider.initialize()

    with respx.mock:
        respx.post("https://api.sarvam.ai/text-to-speech").mock(
            return_value=httpx.Response(200, json={"audios": ["SGVsbG8="]}) # "Hello" in base64
        )

        request = AudioRequest(text="hello", language="en-IN")
        response = await provider.synthesize(request)

        assert response.audio_data == b"Hello"

    await provider.shutdown()
