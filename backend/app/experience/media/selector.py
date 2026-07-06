from abc import ABC, abstractmethod
from typing import Any, List, Dict

class MediaSelector(ABC):
    """Selects and filters media assets without downloading them."""

    @abstractmethod
    def select_images(self, skill_result: Any, safety_decision: Any) -> List[str]:
        pass

    @abstractmethod
    def select_videos(self, skill_result: Any, safety_decision: Any) -> List[str]:
        pass

    @abstractmethod
    def select_icons(self, skill_result: Any) -> List[str]:
        pass
