from backend.app.core.exceptions import KairaException

class CredentialException(KairaException): pass
class PoolExhaustedException(CredentialException): pass
class CredentialUnavailableException(CredentialException): pass
class CredentialAuthenticationException(CredentialException): pass
