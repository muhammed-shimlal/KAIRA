from abc import ABC, abstractmethod
from backend.app.intelligence.planner.models import ExecutionPlan
from backend.app.execution.results.models import ExecutionResult

class ExecutionEngine(ABC):
    """Abstract base class representing the main Execution Engine."""

    @abstractmethod
    async def execute(self, plan: ExecutionPlan) -> ExecutionResult:
        """Accept a validated execution plan, orchestrate execution, and produce a result."""
        pass
