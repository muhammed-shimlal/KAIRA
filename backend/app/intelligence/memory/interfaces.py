from abc import ABC, abstractmethod
from typing import Any, Dict

class ShortTermMemory(ABC):
    @abstractmethod
    async def remember(self, key: str, value: Any) -> None: pass
    @abstractmethod
    async def recall(self, key: str) -> Any: pass

class LongTermMemory(ABC):
    @abstractmethod
    async def store(self, user_id: str, fact: str) -> None: pass
    @abstractmethod
    async def retrieve(self, user_id: str, query: str) -> list[str]: pass

class WorkingMemory(ABC):
    @abstractmethod
    async def update(self, session_id: str, state: Dict[str, Any]) -> None: pass

class FamilyMemory(ABC):
    @abstractmethod
    async def add_family_fact(self, fact: str) -> None: pass
    @abstractmethod
    async def get_family_facts(self) -> list[str]: pass
