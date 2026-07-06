import time
from typing import Any
from backend.app.skills.registry.registry import SkillRegistry
from backend.app.skills.context.context import SkillContext
from backend.app.skills.models.models import SkillResult, SkillStatus, SkillOutput, SkillExecutionMetrics
from backend.app.core.events import EventBus
from backend.app.skills.events import SkillEvents
from backend.app.skills.exceptions import SkillExecutionException, SkillUnavailableException

class SkillExecutor:
    """Bridge between the Execution Engine and the specific Skill."""

    def __init__(self, registry: SkillRegistry, event_bus: EventBus):
        self.registry = registry
        self.event_bus = event_bus

    async def execute_task(self, task: Any, base_context: SkillContext) -> SkillResult:
        """
        Finds the required skill, verifies it can execute, and runs it.
        task.step.action contains the skill_id required.
        """
        skill_id = getattr(task.step, 'action', None)
        if not skill_id or not self.registry.exists(skill_id):
            raise SkillUnavailableException(f"Skill {skill_id} is unavailable or does not exist.")

        skill = self.registry.get(skill_id)

        self.event_bus.publish(SkillEvents.SKILL_STARTED, skill_id=skill.id, task_id=task.task_id)
        start_time = time.time()

        try:
            if not await skill.can_execute(task, base_context):
                raise SkillExecutionException(f"Skill {skill.id} declined execution of task {task.task_id}.")

            result = await skill.execute(task, base_context)

            # Augment metrics
            result.metrics.execution_time_ms = (time.time() - start_time) * 1000

            self.event_bus.publish(SkillEvents.SKILL_COMPLETED, skill_id=skill.id, task_id=task.task_id)
            return result

        except Exception as e:
            self.event_bus.publish(SkillEvents.SKILL_FAILED, skill_id=skill.id, task_id=task.task_id, error=str(e))
            return SkillResult(
                status=SkillStatus.FAILURE,
                output=SkillOutput(),
                error_message=str(e),
                metrics=SkillExecutionMetrics(execution_time_ms=(time.time() - start_time) * 1000)
            )
