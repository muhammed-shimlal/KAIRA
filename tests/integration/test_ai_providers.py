import pytest
import os
import respx
import httpx
from backend.app.providers.ai.groq import GroqAdapter
from backend.app.providers.models.ai import ChatRequest, Message

@pytest.mark.asyncio
async def test_groq_chat():
    os.environ["GROQ_API_KEY"] = "test"
    adapter = GroqAdapter()
    await adapter.initialize()

    with respx.mock:
        respx.post("https://api.groq.com/openai/v1/chat/completions").mock(
            return_value=httpx.Response(200, json={
                "choices": [{"message": {"role": "assistant", "content": "I am Groq"}}],
                "usage": {"total_tokens": 10}
            })
        )

        req = ChatRequest(messages=[Message(role="user", content="Who are you?")])
        resp = await adapter.chat(req)

        assert resp.message.content == "I am Groq"
        assert resp.usage.total_tokens == 10

    await adapter.close()
