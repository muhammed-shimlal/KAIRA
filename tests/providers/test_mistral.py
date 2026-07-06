import pytest
from unittest.mock import AsyncMock, MagicMock
from backend.app.providers.ai.mistral import MistralAdapter
from backend.app.providers.models.ai import ChatRequest, Message
from backend.app.providers.exceptions import ProviderUnavailableError
from backend.app.providers.credentials.exceptions import PoolExhaustedException

@pytest.fixture
def mock_cred_manager():
    manager = AsyncMock()
    manager.acquire.return_value = ("cred_1", "test_key")
    return manager

@pytest.fixture
def adapter(mock_cred_manager):
    adapter = MistralAdapter()
    adapter.cred_manager = mock_cred_manager
    adapter.client = AsyncMock()
    return adapter

@pytest.mark.asyncio
async def test_initialize():
    adapter = MistralAdapter()
    cred_manager = AsyncMock()
    await adapter.initialize(cred_manager)
    assert adapter.cred_manager == cred_manager
    assert adapter.client is not None
    assert adapter.client.timeout.read == 60.0

@pytest.mark.asyncio
async def test_models():
    adapter = MistralAdapter()
    models = await adapter.models()
    assert len(models) == 2
    assert models[0].id == "mistral-large-latest"
    assert models[1].id == "mistral-small-latest"
    assert models[0].provider == "mistral"
    assert models[0].supports_tools is True

@pytest.mark.asyncio
async def test_chat_success(adapter):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "choices": [{"message": {"role": "assistant", "content": "Hello Mistral"}}],
        "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}
    }
    adapter.client.post.return_value = mock_response

    request = ChatRequest(messages=[Message(role="user", content="Hi")])
    response = await adapter.chat(request)

    assert response.message.content == "Hello Mistral"
    assert response.usage.total_tokens == 15
    adapter.cred_manager.report_success.assert_called_once()

@pytest.mark.asyncio
async def test_chat_pool_exhausted(adapter):
    adapter.cred_manager.acquire.side_effect = PoolExhaustedException("Empty")
    
    request = ChatRequest(messages=[Message(role="user", content="Hi")])
    with pytest.raises(ProviderUnavailableError):
        await adapter.chat(request)

@pytest.mark.asyncio
async def test_chat_retry_on_429(adapter):
    mock_response_fail = MagicMock()
    mock_response_fail.status_code = 429
    
    mock_response_success = MagicMock()
    mock_response_success.status_code = 200
    mock_response_success.json.return_value = {
        "choices": [{"message": {"role": "assistant", "content": "Success on retry"}}],
        "usage": {}
    }
    
    adapter.client.post.side_effect = [mock_response_fail, mock_response_success]
    
    request = ChatRequest(messages=[Message(role="user", content="Hi")])
    response = await adapter.chat(request)
    
    assert response.message.content == "Success on retry"
    # Should have called acquire twice
    assert adapter.cred_manager.acquire.call_count == 2
    # Should have reported one failure and one success
    adapter.cred_manager.report_failure.assert_called_once()
    adapter.cred_manager.report_success.assert_called_once()
