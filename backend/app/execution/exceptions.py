from backend.app.core.exceptions import KairaException

class ExecutionException(KairaException):
    """Base exception for the Execution Engine."""

class TaskExecutionException(ExecutionException):
    """Raised when a specific execution task fails."""

class DependencyException(ExecutionException):
    """Raised when task dependencies cannot be resolved or are cyclic."""

class ExecutionTimeoutException(ExecutionException):
    """Raised when execution exceeds the permitted time limit."""
