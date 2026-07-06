from typing import Any
from backend.app.skills.registry.registry import SkillRegistry
from backend.app.skills.loader.loader import SkillLoader
from backend.app.skills.context.context import SkillContext
from backend.app.core.events import EventBus
from backend.app.skills.events import SkillEvents

class SkillManager:
    """Orchestrates the discovery, initialization, and lifecycle of all skills."""

    def __init__(self, registry: SkillRegistry, event_bus: EventBus, global_context: SkillContext):
        self.registry = registry
        self.event_bus = event_bus
        self.global_context = global_context

    async def initialize_skills(self) -> None:
        skill_classes = SkillLoader.discover_skills()

        for skill_cls in skill_classes:
            try:
                skill_instance = skill_cls()

                # Validation check
                if skill_instance.enabled:
                    await skill_instance.initialize(self.global_context)
                    self.registry.register(skill_instance)

                    self.event_bus.publish(SkillEvents.SKILL_INITIALIZED, skill_id=skill_instance.id)
                    self.event_bus.publish(SkillEvents.SKILL_LOADED, skill_id=skill_instance.id)
                else:
                    self.event_bus.publish(SkillEvents.SKILL_DISABLED, skill_id=skill_instance.id)
            except Exception as e:
                # Log failure
                pass

    async def shutdown_skills(self) -> None:
        for skill in self.registry.list():
            await skill.shutdown()

    async def enable(self, skill_id: str) -> None: pass
    async def disable(self, skill_id: str) -> None: pass
    async def reload(self) -> None: pass
    async def health_check(self) -> dict: return await self.registry.health()
