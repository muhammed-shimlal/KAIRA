from backend.app.intelligence.intent.classifier import IntentClassifier
from backend.app.intelligence.planner.planner import Planner
from backend.app.intelligence.decision.engine import DecisionEngine
from backend.app.intelligence.routing.models import RouteResult
from backend.app.core.events import EventBus
from backend.app.intelligence.events import IntelligenceEvents

class RequestRouter:
    """Connects the flow from Intent -> Planner -> Decision Engine -> Execution Plan."""

    def __init__(self, classifier: IntentClassifier, planner: Planner, decision_engine: DecisionEngine, event_bus: EventBus):
        self.classifier = classifier
        self.planner = planner
        self.decision_engine = decision_engine
        self.event_bus = event_bus

    async def route(self, user_input: str) -> RouteResult:
        # 1. Detect Intent
        intent = await self.classifier.classify(user_input)
        self.event_bus.publish(IntelligenceEvents.INTENT_DETECTED, intent=intent)

        # 2. Create Plan
        plan = await self.planner.create_plan(intent)
        self.event_bus.publish(IntelligenceEvents.PLAN_CREATED, plan=plan)

        # 3. Make Decisions
        decision = await self.decision_engine.evaluate(plan)
        self.event_bus.publish(IntelligenceEvents.DECISION_COMPLETED, decision=decision)

        return RouteResult(
            intent=intent,
            plan=plan,
            decision=decision
        )
