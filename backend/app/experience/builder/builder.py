from abc import ABC, abstractmethod
from typing import Any
from backend.app.experience.models.models import ResponsePackage

class ResponseBuilder(ABC):
    """Constructs the final ResponsePackage."""

    @abstractmethod
    def build(self, 
              intent: Any, 
              execution_result: Any, 
              skill_result: Any, 
              request_context: Any, 
              provider_metadata: Any, 
              safety_decision: Any, 
              language_decision: Any) -> ResponsePackage:
        pass
