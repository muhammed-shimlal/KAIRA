from backend.app.core.exceptions import KairaException

class LanguageException(KairaException):
    """Base exception for the Language Service."""

class TranslationException(LanguageException): pass
class DetectionException(LanguageException): pass
class TransliterationException(LanguageException): pass
