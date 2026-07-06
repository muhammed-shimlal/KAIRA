from abc import ABC, abstractmethod
from backend.app.intelligence.planner.models import ExecutionPlan
from backend.app.intelligence.decision.models import DecisionResult

class DecisionEngine(ABC):
    """Abstract base class for making dynamic system decisions based on plans."""

    @abstractmethod
    async def evaluate(self, plan: ExecutionPlan) -> DecisionResult:
        """Evaluate the plan and make concrete provider, model, and safety decisions."""
        pass
