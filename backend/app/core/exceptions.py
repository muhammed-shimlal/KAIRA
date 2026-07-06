class KairaException(Exception):
    """Base exception for all KAIRA errors."""
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class ConfigurationError(KairaException):
    """Raised when there is a configuration issue."""

class ProviderError(KairaException):
    """Raised when an external provider fails."""

class ValidationError(KairaException):
    """Raised on validation issues."""

class SystemError(KairaException):
    """Raised on internal system failures."""
