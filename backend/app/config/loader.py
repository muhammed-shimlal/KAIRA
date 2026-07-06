import json
from pathlib import Path
from backend.app.core.paths import CONFIG_DIR
from backend.app.core.exceptions import ConfigurationError

def load_json_config(filename: str) -> dict:
    file_path = CONFIG_DIR / filename
    if not file_path.exists():
        raise ConfigurationError(f"Configuration file not found: {filename}")
    try:
        content = file_path.read_text(encoding="utf-8")
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ConfigurationError(f"Invalid JSON in {filename}: {str(e)}")
    except Exception as e:
        raise ConfigurationError(f"Failed to read {filename}: {str(e)}")
