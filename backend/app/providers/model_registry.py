from typing import List, Optional
from backend.app.providers.models.common import ModelInfo

class ModelRegistry:
    """Centralized registry for AI Models metadata."""

    def __init__(self):
        self._models: List[ModelInfo] = []

    def register_model(self, model: ModelInfo) -> None:
        self._models.append(model)

    def list_all(self) -> List[ModelInfo]:
        return self._models

    def find_by_name(self, name: str) -> Optional[ModelInfo]:
        for m in self._models:
            if m.name == name:
                return m
        return None

    def find_supporting_vision(self) -> List[ModelInfo]:
        return [] # Architecture placeholder

    def find_supporting_streaming(self) -> List[ModelInfo]:
        return [] # Architecture placeholder

    def find_supporting_reasoning(self) -> List[ModelInfo]:
        return [] # Architecture placeholder

    def find_cheapest(self) -> Optional[ModelInfo]:
        return None # Architecture placeholder

    def find_fastest(self) -> Optional[ModelInfo]:
        return None # Architecture placeholder

    def find_default(self) -> Optional[ModelInfo]:
        return None # Architecture placeholder
