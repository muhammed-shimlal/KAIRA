from backend.app.core.exceptions import KairaException

class ExperienceException(KairaException):
    """Base exception for the Experience Engine."""

class LayoutException(ExperienceException):
    """Raised when layout resolution fails."""

class MediaSelectionException(ExperienceException):
    """Raised when media selection or filtering fails."""

class RenderingException(ExperienceException):
    """Raised when the response package cannot be built or rendered."""
