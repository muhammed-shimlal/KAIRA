from abc import ABC, abstractmethod
from typing import List, Any
from backend.app.skills.models.models import SkillCategory, SkillResult
from backend.app.skills.context.context import SkillContext

class Skill(ABC):
    """Abstract Base Class representing a plugin capability in the KAIRA ecosystem."""

    @property
    @abstractmethod
    def id(self) -> str: pass

    @property
    @abstractmethod
    def name(self) -> str: pass

    @property
    @abstractmethod
    def description(self) -> str: pass

    @property
    @abstractmethod
    def version(self) -> str: pass

    @property
    @abstractmethod
    def category(self) -> SkillCategory: pass

    @property
    @abstractmethod
    def capabilities(self) -> List[str]: pass

    @property
    @abstractmethod
    def enabled(self) -> bool: pass

    @abstractmethod
    async def initialize(self, context: SkillContext) -> None:
        """Called once when the skill is loaded by the system."""
        pass

    @abstractmethod
    async def can_execute(self, task: Any, context: SkillContext) -> bool:
        """Pre-flight check if the skill can handle the given ExecutionTask."""
        pass

    @abstractmethod
    async def execute(self, task: Any, context: SkillContext) -> SkillResult:
        """The main execution logic of the skill."""
        pass

    @abstractmethod
    async def shutdown(self) -> None:
        """Called when the system shuts down or the skill is unloaded."""
        pass

    @abstractmethod
    async def health(self) -> str:
        """Returns the current health status of the skill."""
        pass
