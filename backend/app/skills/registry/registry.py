from typing import Dict, List, Optional
from backend.app.skills.base.skill import Skill
from backend.app.skills.exceptions import SkillConfigurationException

class SkillRegistry:
    """Runtime registry managing all active skills in the system."""

    def __init__(self):
        self._skills: Dict[str, Skill] = {}

    def register(self, skill: Skill) -> None:
        if skill.id in self._skills:
            raise SkillConfigurationException(f"Skill with ID {skill.id} is already registered.")
        self._skills[skill.id] = skill

    def unregister(self, skill_id: str) -> None:
        if skill_id in self._skills:
            del self._skills[skill_id]

    def get(self, skill_id: str) -> Skill:
        if skill_id not in self._skills:
            raise SkillConfigurationException(f"Skill {skill_id} not found in registry.")
        return self._skills[skill_id]

    def exists(self, skill_id: str) -> bool:
        return skill_id in self._skills

    def list(self) -> List[Skill]:
        return list(self._skills.values())

    async def health(self) -> Dict[str, str]:
        return {skill_id: await skill.health() for skill_id, skill in self._skills.items()}
