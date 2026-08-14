class AutomationException(Exception):
    """Base class for automation exceptions."""
    pass

class RateLimitExceededException(AutomationException):
    """Raised when VFS actively rate-limits the current IP/Session."""
    pass
