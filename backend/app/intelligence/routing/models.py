from pydantic import BaseModel
from backend.app.intelligence.intent.models import IntentResult
from backend.app.intelligence.planner.models import ExecutionPlan
from backend.app.intelligence.decision.models import DecisionResult

class RouteResult(BaseModel):
    intent: IntentResult
    plan: ExecutionPlan
    decision: DecisionResult
