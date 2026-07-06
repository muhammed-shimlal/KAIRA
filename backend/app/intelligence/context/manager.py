from abc import ABC, abstractmethod
from backend.app.intelligence.context.models import RequestContext, SessionContext, ConversationContext

class ContextManager(ABC):
    """Abstract base class for managing conversational and request contexts."""

    @abstractmethod
    async def get_request_context(self, request_id: str) -> RequestContext:
        pass

    @abstractmethod
    async def get_session_context(self, session_id: str) -> SessionContext:
        pass

    @abstractmethod
    async def get_conversation_context(self, session_id: str) -> ConversationContext:
        pass
