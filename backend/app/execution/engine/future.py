from abc import ABC, abstractmethod
from typing import Any

class RetryStrategy(ABC):
    @abstractmethod
    async def should_retry(self, task_id: str, attempt: int, error: Exception) -> bool: pass

class TimeoutManager(ABC):
    @abstractmethod
    async def enforce_timeout(self, task_id: str, timeout_ms: int) -> None: pass

class CancellationManager(ABC):
    @abstractmethod
    async def cancel_execution(self, execution_id: str) -> None: pass

class BackgroundTaskManager(ABC):
    @abstractmethod
    async def run_in_background(self, task: Any) -> str: pass

class DistributedExecutionEngine(ABC):
    @abstractmethod
    async def distribute_task(self, task: Any, node_id: str) -> None: pass

class StreamingExecution(ABC):
    @abstractmethod
    async def stream_results(self, execution_id: str) -> Any: pass
