from backend.app.services.language.events import LanguageEvents
from backend.app.core.events import EventBus

class ThinkingLanguageManager:
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus

    def select_thinking_language(self, input_language: str, config_thinking_language: str) -> str:
        """
        Decides the optimal language for AI reasoning.
        Most LLMs reason vastly better in English than Malayalam.
        """
        selected = config_thinking_language
        if input_language.startswith("ml"):
            selected = "en-US" # Force English reasoning for Malayalam inputs

        self.event_bus.publish(LanguageEvents.THINKING_LANGUAGE_SELECTED, language=selected)
        return selected
