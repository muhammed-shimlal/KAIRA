from abc import ABC, abstractmethod
from backend.app.execution.tasks.models import ExecutionTask, TaskContext
from backend.app.execution.results.models import TaskResult

class TaskExecutor(ABC):
    """Abstract base class for executing a single, decoupled plan step."""

    @abstractmethod
    async def execute_task(self, task: ExecutionTask, context: TaskContext) -> TaskResult:
        """Execute a generic task without knowing about providers or skills directly."""
        pass
