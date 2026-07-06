from backend.app.intelligence.intent.classifier import IntentClassifier
from backend.app.intelligence.intent.models import IntentResult, Intent, IntentCategory, IntentConfidence
from backend.app.intelligence.planner.planner import Planner
from backend.app.intelligence.planner.models import ExecutionPlan, Plan
from backend.app.intelligence.decision.engine import DecisionEngine
from backend.app.intelligence.decision.models import DecisionResult, ProviderSelection, ModelSelection, LanguageDecision, InternetDecision, SafetyDecision, ExperienceDecision, SafetyStatus, InternetRequired

class FakeIntentClassifier(IntentClassifier):
    async def classify(self, user_input: str) -> IntentResult:
        return IntentResult(primary_intent=Intent(category=IntentCategory.UNKNOWN, confidence=IntentConfidence.LOW, score=0.0))

class FakePlanner(Planner):
    async def create_plan(self, intent: IntentResult) -> ExecutionPlan:
        return ExecutionPlan(primary_plan=Plan(plan_id="fake"), expected_output_type="text")

class FakeDecisionEngine(DecisionEngine):
    async def evaluate(self, plan: ExecutionPlan) -> DecisionResult:
        return DecisionResult(
            provider=ProviderSelection(provider_name="fake", priority="PRIMARY"),
            model=ModelSelection(model_name="fake-model"),
            language=LanguageDecision(input_language="English", output_language="English"),
            internet=InternetDecision(status=InternetRequired.CACHED_DATA, reason="fake"),
            safety=SafetyDecision(status=SafetyStatus.ALLOWED, reason="fake"),
            experience=ExperienceDecision(response_type="Voice")
        )
