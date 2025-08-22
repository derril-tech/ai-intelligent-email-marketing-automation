"""
Custom exceptions for SkyMail AI.

This module defines custom exception classes for better error handling.
"""

from typing import Any, Dict, Optional


class SkyMailException(Exception):
    """Base exception class for SkyMail AI."""
    
    def __init__(
        self,
        message: str,
        status_code: int = 500,
        error_type: str = "InternalError",
        details: Optional[Dict[str, Any]] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.error_type = error_type
        self.details = details or {}
        super().__init__(self.message)


class ValidationError(SkyMailException):
    """Raised when input validation fails."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            status_code=400,
            error_type="ValidationError",
            details=details,
        )


class AuthenticationError(SkyMailException):
    """Raised when authentication fails."""
    
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(
            message=message,
            status_code=401,
            error_type="AuthenticationError",
        )


class AuthorizationError(SkyMailException):
    """Raised when authorization fails."""
    
    def __init__(self, message: str = "Insufficient permissions"):
        super().__init__(
            message=message,
            status_code=403,
            error_type="AuthorizationError",
        )


class NotFoundError(SkyMailException):
    """Raised when a resource is not found."""
    
    def __init__(self, message: str, resource_type: str = "Resource"):
        super().__init__(
            message=message,
            status_code=404,
            error_type="NotFoundError",
            details={"resource_type": resource_type},
        )


class ConflictError(SkyMailException):
    """Raised when a resource conflict occurs."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            status_code=409,
            error_type="ConflictError",
            details=details,
        )


class RateLimitError(SkyMailException):
    """Raised when rate limit is exceeded."""
    
    def __init__(self, message: str = "Rate limit exceeded", retry_after: int = 60):
        super().__init__(
            message=message,
            status_code=429,
            error_type="RateLimitError",
            details={"retry_after": retry_after},
        )


class ExternalServiceError(SkyMailException):
    """Raised when external service call fails."""
    
    def __init__(self, message: str, service: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            status_code=502,
            error_type="ExternalServiceError",
            details={**(details or {}), "service": service},
        )


class ConfigurationError(SkyMailException):
    """Raised when configuration is invalid."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            status_code=500,
            error_type="ConfigurationError",
            details=details,
        )


# Alias for backward compatibility
CustomException = SkyMailException
