from backend.app.core.exceptions import KairaException

class ProviderException(KairaException):
    """Base exception for all provider-related errors."""

class ProviderConfigurationError(ProviderException):
    """Raised when a provider is misconfigured."""

class ProviderConnectionError(ProviderException):
    """Raised when a connection to a provider fails."""

class ProviderAuthenticationError(ProviderException):
    """Raised when provider authentication fails."""

class ProviderUnavailableError(ProviderException):
    """Raised when a provider service is currently unavailable."""
