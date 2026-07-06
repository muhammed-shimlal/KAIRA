from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class PlanStep(BaseModel):
    step_id: str
    action: str
    parameters: Dict[str, Any] = Field(default_factory=dict)
    dependencies: List[str] = Field(default_factory=list)

class Plan(BaseModel):
    plan_id: str
    steps: List[PlanStep] = Field(default_factory=list)

class ExecutionPlan(BaseModel):
    primary_plan: Plan
    fallback_plan: Optional[Plan] = None
    expected_output_type: str
