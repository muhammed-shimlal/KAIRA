from abc import ABC, abstractmethod
from backend.app.intelligence.intent.models import IntentResult
from backend.app.intelligence.planner.models import ExecutionPlan

class Planner(ABC):
    """Abstract base class for generating execution plans from intents."""

    @abstractmethod
    async def create_plan(self, intent: IntentResult) -> ExecutionPlan:
        """Generate an execution plan detailing skills, providers, and fallbacks."""
        pass
