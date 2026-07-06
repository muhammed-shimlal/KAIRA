from abc import ABC, abstractmethod
from typing import Any
from backend.app.experience.models.models import ResponsePackage

class ExperienceEngine(ABC):
    """
    The orchestrator for the Experience Layer.
    Coordinates Layout, Media, Voice, Selection, and Building.
    """

    @abstractmethod
    async def generate_experience(self, 
                                  intent: Any,
                                  execution_result: Any,
                                  skill_result: Any,
                                  request_context: Any,
                                  provider_metadata: Any,
                                  safety_decision: Any,
                                  language_decision: Any) -> ResponsePackage:
        pass
