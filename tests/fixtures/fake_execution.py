from backend.app.intelligence.planner.models import PlanStep
from backend.app.execution.tasks.models import ExecutionTask, TaskState, TaskPriority
from backend.app.execution.results.models import TaskResult, ExecutionResult, ExecutionStatus, ExecutionMetrics
from backend.app.execution.executor.executor import TaskExecutor
from backend.app.execution.engine.engine import ExecutionEngine
from backend.app.intelligence.planner.models import ExecutionPlan

class FakeTaskExecutor(TaskExecutor):
    async def execute_task(self, task, context) -> TaskResult:
        return TaskResult(task_id=task.task_id, success=True)

class FakeExecutionEngine(ExecutionEngine):
    async def execute(self, plan: ExecutionPlan) -> ExecutionResult:
        metrics = ExecutionMetrics(start_time=0.0)
        return ExecutionResult(execution_id="fake", status=ExecutionStatus.COMPLETED, metrics=metrics)
