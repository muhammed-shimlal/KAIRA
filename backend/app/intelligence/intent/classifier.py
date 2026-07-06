from abc import ABC, abstractmethod
from backend.app.intelligence.intent.models import IntentResult

class IntentClassifier(ABC):
    """Abstract base class for classifying user requests into intents."""

    @abstractmethod
    async def classify(self, user_input: str) -> IntentResult:
        """Classify the input string into a strongly typed IntentResult."""
        pass
