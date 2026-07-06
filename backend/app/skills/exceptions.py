from backend.app.core.exceptions import KairaException

class SkillException(KairaException):
    """Base exception for the Skill Framework."""

class SkillConfigurationException(SkillException):
    """Raised when a skill is improperly configured."""

class SkillExecutionException(SkillException):
    """Raised when a skill fails during execution."""

class SkillUnavailableException(SkillException):
    """Raised when a requested skill is disabled or unavailable."""
