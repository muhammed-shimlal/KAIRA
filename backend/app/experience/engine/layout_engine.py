from abc import ABC, abstractmethod
from typing import Any
from backend.app.experience.layouts.layouts import LayoutDefinition

class LayoutEngine(ABC):
    """Determines the most appropriate layout definition for the UI."""

    @abstractmethod
    def select_layout(self, skill_result: Any, intent: Any) -> LayoutDefinition:
        pass
