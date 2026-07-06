from abc import ABC, abstractmethod
from typing import Dict, List
from backend.app.execution.tasks.models import TaskState, ExecutionTask

class ProgressTracker(ABC):
    """Abstract base class for tracking overall execution progress."""

    @abstractmethod
    def track_started(self, execution_id: str) -> None: pass

    @abstractmethod
    def update_task_state(self, execution_id: str, task_id: str, state: TaskState) -> None: pass

    @abstractmethod
    def get_progress_percentage(self, execution_id: str) -> float: pass

    @abstractmethod
    def get_execution_time(self, execution_id: str) -> float: pass
