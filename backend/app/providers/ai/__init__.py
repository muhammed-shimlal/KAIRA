from backend.app.providers.factory import ProviderFactory
from backend.app.providers.ai.openai import OpenAIAdapter
from backend.app.providers.ai.groq import GroqAdapter
from backend.app.providers.ai.openrouter import OpenRouterAdapter
from backend.app.providers.ai.gemini import GeminiAdapter
from backend.app.providers.ai.claude import ClaudeAdapter
from backend.app.providers.ai.deepseek import DeepSeekAdapter
from backend.app.providers.ai.qwen import QwenAdapter
from backend.app.providers.ai.zai import ZAIAdapter
from backend.app.providers.ai.mistral import MistralAdapter
from backend.app.providers.ai.ollama import OllamaAdapter

def register_all_adapters() -> None:
    ProviderFactory.register("openai", OpenAIAdapter)
    ProviderFactory.register("groq", GroqAdapter)
    ProviderFactory.register("openrouter", OpenRouterAdapter)
    ProviderFactory.register("gemini", GeminiAdapter)
    ProviderFactory.register("claude", ClaudeAdapter)
    ProviderFactory.register("deepseek", DeepSeekAdapter)
    ProviderFactory.register("qwen", QwenAdapter)
    ProviderFactory.register("zai", ZAIAdapter)
    ProviderFactory.register("mistral", MistralAdapter)
    ProviderFactory.register("ollama", OllamaAdapter)
