from pydantic import BaseModel, Field
from typing import Any, Dict, Optional

class SkillContext(BaseModel):
    """
    Aggregates all necessary dependencies and state for a Skill to execute safely.
    Types are loosely bound where external layers haven't strictly defined models yet.
    """
    request_context: Any = None
    execution_context: Any = None
    provider_manager: Any = None
    configuration: Any = None
    logger: Any = None
    event_bus: Any = None

    current_language: str = "en"
    current_user: Optional[str] = None
    current_device: Optional[str] = None
    current_session: Optional[str] = None

    model_config = {"arbitrary_types_allowed": True}
