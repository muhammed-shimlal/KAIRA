from abc import ABC, abstractmethod
from typing import Any, List
from backend.app.experience.cards.cards import DashboardCard

class ExperienceSelector(ABC):
    """Determines which specific cards and features to include in the response."""

    @abstractmethod
    def select_cards(self, skill_result: Any, layout: Any) -> List[DashboardCard]:
        pass

    @abstractmethod
    def should_include_voice(self, skill_result: Any) -> bool:
        pass
