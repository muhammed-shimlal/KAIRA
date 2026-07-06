from backend.app.core.exceptions import KairaException

class SpeechException(KairaException):
    """Base exception for the Speech Pipeline."""

class AudioException(SpeechException):
    """Raised when audio format or buffer issues occur."""

class RecognitionException(SpeechException):
    """Raised when Speech-To-Text fails."""

class SynthesisException(SpeechException):
    """Raised when Text-To-Speech fails."""

class ConversationException(SpeechException):
    """Raised on session, timeout, or lifecycle errors."""
