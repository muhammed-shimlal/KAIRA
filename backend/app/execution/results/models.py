from pydantic import BaseModel, Field
from enum import Enum
from typing import Dict, Any, List, Optional
from backend.app.execution.tasks.models import ExecutionTask

class ExecutionStatus(str, Enum):
    STARTED = "Started"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    CANCELLED = "Cancelled"

class TaskResult(BaseModel):
    task_id: str
    success: bool
    output: Dict[str, Any] = Field(default_factory=dict)
    error_message: Optional[str] = None
    execution_time_ms: float = 0.0

class ExecutionMetrics(BaseModel):
    start_time: float
    end_time: Optional[float] = None
    duration_ms: float = 0.0
    total_tasks: int = 0
    completed_tasks: int = 0
    failed_tasks: int = 0

class ExecutionResult(BaseModel):
    execution_id: str
    status: ExecutionStatus
    task_results: List[TaskResult] = Field(default_factory=list)
    metrics: ExecutionMetrics

class ExecutionSummary(BaseModel):
    execution_id: str
    status: str
    duration_ms: float
    is_success: bool
