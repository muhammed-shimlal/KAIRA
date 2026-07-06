from abc import ABC, abstractmethod
from typing import List
from backend.app.intelligence.planner.models import ExecutionPlan
from backend.app.execution.tasks.models import ExecutionTask

class ExecutionPipeline(ABC):
    """Abstract base class for building an execution order from an ExecutionPlan."""

    @abstractmethod
    def build_pipeline(self, plan: ExecutionPlan) -> List[ExecutionTask]:
        """Transform a plan into a structured pipeline of executable tasks."""
        pass

    @abstractmethod
    def is_sequential(self) -> bool:
        pass

    @abstractmethod
    def is_parallel(self) -> bool:
        pass
