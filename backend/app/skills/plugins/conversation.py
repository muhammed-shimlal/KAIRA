import time
from typing import List, Any
from backend.app.skills.base.skill import Skill
from backend.app.skills.models.models import SkillCategory, SkillResult, SkillStatus, SkillOutput, SkillExecutionMetrics
from backend.app.skills.context.context import SkillContext
from backend.app.providers.models.ai import ChatRequest, Message

class ConversationSkill(Skill):
    @property
    def id(self) -> str: return "conversation"
    @property
    def name(self) -> str: return "Conversation"
    @property
    def description(self) -> str: return "Handles general open-ended conversation using AI Providers."
    @property
    def version(self) -> str: return "1.0.0"
    @property
    def category(self) -> SkillCategory: return SkillCategory.CONVERSATION
    @property
    def capabilities(self) -> List[str]: return ["chat", "reasoning"]
    @property
    def enabled(self) -> bool: return True

    async def initialize(self, context: SkillContext) -> None: pass
    async def can_execute(self, task: Any, context: SkillContext) -> bool: return True

    async def execute(self, task: Any, context: SkillContext) -> SkillResult:
        start_time = time.time()

        pm = context.provider_manager
        # Select the default AI provider
        # Assuming task.step.parameters contains the user's prompt
        user_prompt = "Hello KAIRA"
        if hasattr(task, 'step') and hasattr(task.step, 'parameters'):
            user_prompt = task.step.parameters.get("prompt", user_prompt)

        req = ChatRequest(
            messages=[Message(role="user", content=user_prompt)],
            temperature=0.7
        )

        # Get AI provider (in a real scenario, the intelligence layer configures which provider to use)
        # We will use the first available ai provider or hardcode Groq for demonstration
        provider_name = "ai.groq"
        if pm.registry.exists(provider_name):
            ai_provider = pm.registry.get(provider_name)
        else:
            # Fallback to whatever is registered
            ai_provider = next((pm.registry.get(k) for k in pm.registry.list() if k.startswith("ai.")), None)

        if not ai_provider:
            return SkillResult(
                status=SkillStatus.FAILURE, 
                output=SkillOutput(), 
                error_message="No AI Provider available."
            )

        resp = await ai_provider.chat(req)

        metrics = SkillExecutionMetrics(
            execution_time_ms=(time.time() - start_time) * 1000,
            tokens_used=resp.usage.total_tokens,
            api_calls_made=1
        )

        return SkillResult(
            status=SkillStatus.SUCCESS, 
            output=SkillOutput(text_response=resp.message.content),
            metrics=metrics
        )

    async def shutdown(self) -> None: pass
    async def health(self) -> str: return "Healthy"
