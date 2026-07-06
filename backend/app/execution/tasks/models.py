from pydantic import BaseModel, Field
from enum import Enum
from typing import Dict, Any, List, Optional
from backend.app.intelligence.planner.models import PlanStep

class TaskState(str, Enum):
    PENDING = "Pending"
    RUNNING = "Running"
    COMPLETED = "Completed"
    FAILED = "Failed"
    CANCELLED = "Cancelled"

class TaskPriority(str, Enum):
    LOW = "Low"
    NORMAL = "Normal"
    HIGH = "High"
    CRITICAL = "Critical"

class TaskDependency(BaseModel):
    task_id: str
    required_state: TaskState = TaskState.COMPLETED

class TaskContext(BaseModel):
    execution_id: str
    shared_data: Dict[str, Any] = Field(default_factory=dict)

class ExecutionTask(BaseModel):
    task_id: str
    step: PlanStep
    state: TaskState = TaskState.PENDING
    priority: TaskPriority = TaskPriority.NORMAL
    dependencies: List[TaskDependency] = Field(default_factory=list)
