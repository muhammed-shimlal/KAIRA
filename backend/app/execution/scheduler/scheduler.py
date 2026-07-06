from abc import ABC, abstractmethod
from typing import List
from backend.app.execution.tasks.models import ExecutionTask

class TaskScheduler(ABC):
    """Abstract base class for determining execution readiness based on dependencies."""

    @abstractmethod
    def get_ready_tasks(self, pending_tasks: List[ExecutionTask]) -> List[ExecutionTask]:
        """Return tasks whose dependencies have been fully resolved."""
        pass

    @abstractmethod
    def mark_task_completed(self, task_id: str) -> None:
        pass

    @abstractmethod
    def mark_task_failed(self, task_id: str) -> None:
        pass
