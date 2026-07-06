from typing import List, Any
from backend.app.skills.base.skill import Skill
from backend.app.skills.models.models import SkillCategory, SkillResult, SkillStatus, SkillOutput
from backend.app.skills.context.context import SkillContext

class WeatherSkill(Skill):
    @property
    def id(self) -> str: return "weather"
    @property
    def name(self) -> str: return "WeatherSkill"
    @property
    def description(self) -> str: return "Placeholder for WeatherSkill functionality."
    @property
    def version(self) -> str: return "1.0.0"
    @property
    def category(self) -> SkillCategory: return SkillCategory.UTILITY
    @property
    def capabilities(self) -> List[str]: return []
    @property
    def enabled(self) -> bool: return True

    async def initialize(self, context: SkillContext) -> None: pass
    async def can_execute(self, task: Any, context: SkillContext) -> bool: return True
    async def execute(self, task: Any, context: SkillContext) -> SkillResult:
        return SkillResult(status=SkillStatus.SUCCESS, output=SkillOutput(text_response="Mock weather execution"))
    async def shutdown(self) -> None: pass
    async def health(self) -> str: return "Healthy"
