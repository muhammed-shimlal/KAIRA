from abc import ABC, abstractmethod
from backend.app.experience.models.models import ResponsePackage

class Renderer(ABC):
    """Translates the ResponsePackage into a UI-neutral structure (e.g., JSON dict) for the client."""

    @abstractmethod
    def render(self, package: ResponsePackage) -> dict:
        """Outputs a structured dictionary; NEVER generates HTML/CSS."""
        pass
