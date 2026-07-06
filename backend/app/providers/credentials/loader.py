import os
import uuid
import structlog
from typing import Dict
from backend.app.providers.credentials.pool import CredentialPool
from backend.app.providers.credentials.credential import CredentialEntity
from backend.app.providers.credentials.models import Credential, CredentialHealth, CredentialStatus
from backend.app.core.settings import AppSettings

logger = structlog.get_logger(__name__)

class CredentialLoader:
    @staticmethod
    def load_pools_from_env() -> Dict[str, CredentialPool]:
        pools = {}

        prefixes = {
            "SARVAM": "sarvam",
            "GROQ": "groq",
            "GEMINI": "gemini",
            "OPENROUTER": "openrouter",
            "DEEPSEEK": "deepseek",
            "QWEN": "qwen",
            "ZAI": "zai",
            "MINIMAX": "minimax",
            "KIMI": "kimi",
            "OPENAI": "openai",
            "MISTRAL": "mistral",
            "GOOGLE_SEARCH": "google",
            "TAVILY": "tavily",
            "BRAVE_SEARCH": "brave",
            "DUCKDUCKGO": "duckduckgo",
            "EXA": "exa",
            "YOUTUBE": "youtube",
            "GOOGLE_MAPS": "googlemaps",
            "OPENSTREETMAP": "openstreetmap",
            "WIKIPEDIA": "wikipedia"
        }

        seen_api_keys = set()

        for env_prefix, provider in prefixes.items():
            try:
                config = AppSettings.get_provider_config(env_prefix)
                if not config.get("enabled", True): # defaulting to True for new providers if missing
                    continue
            except Exception:
                pass # If it's missing in AppSettings, we still try to load keys if they exist

            creds_dict = AppSettings.get_credentials_for_prefix(f"{env_prefix}_API_KEY")
            
            # Special case for Google CSE ID
            cse_id = os.environ.get("GOOGLE_CSE_ID", None)

            if creds_dict:
                pools[provider] = CredentialPool(provider)

                for env_key, env_val in creds_dict.items():
                    if env_val in seen_api_keys:
                        continue

                    seen_api_keys.add(env_val)
                    
                    cred = Credential(
                        id=str(uuid.uuid4()),
                        provider=provider,
                        display_name=f"{provider}_{env_key.replace(env_prefix + '_API_KEY', '').strip('_') or 'default'}",
                        environment_variable=env_key,
                        api_key=env_val,
                        health=CredentialHealth(status=CredentialStatus.HEALTHY)
                    )
                    
                    # Store CSE ID in metadata if it's google search
                    if provider == "google" and cse_id:
                        cred.metadata = {"cse_id": cse_id}
                        
                    pools[provider].add(CredentialEntity(cred))
                    logger.info("Loaded credential", provider=provider, env_variable=env_key)

        return pools
