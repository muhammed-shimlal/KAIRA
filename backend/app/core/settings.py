import os
import re
from typing import Dict, Any, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()  # Ensure .env is loaded

class AppSettings(BaseSettings):
    environment: str = "development"
    debug: bool = False

    default_ai_provider: Optional[str] = None
    default_stt_provider: str = "sarvam"
    default_tts_provider: str = "sarvam"
    default_translation_provider: str = "sarvam"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @classmethod
    def get_credentials_for_prefix(cls, prefix: str) -> Dict[str, str]:
        """
        Returns a dictionary mapping the exact environment variable name to its value.
        Matches `<PREFIX>` exactly or `<PREFIX>_*`.
        """
        matching = {}
        pattern = re.compile(rf"^{re.escape(prefix)}(_\d+)?$")

        for key, value in os.environ.items():
            if pattern.match(key) and value.strip():
                matching[key] = value.strip()

        return matching

    @classmethod
    def get_provider_config(cls, provider_prefix: str) -> Dict[str, Any]:
        """
        Returns the base URL, default model, and enabled status for a provider prefix
        (e.g., 'GROQ' -> looks for GROQ_ENABLED, GROQ_BASE_URL, GROQ_DEFAULT_MODEL).
        """
        enabled = str(os.environ.get(f"{provider_prefix}_ENABLED", "true")).lower() == "true"
        base_url = os.environ.get(f"{provider_prefix}_BASE_URL", "")
        default_model = os.environ.get(f"{provider_prefix}_DEFAULT_MODEL", "")

        return {
            "enabled": enabled,
            "base_url": base_url,
            "default_model": default_model
        }
