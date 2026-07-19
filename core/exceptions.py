"""
exceptions.py

Custom exceptions used throughout the application.
"""


class ApplicationError(Exception):
    """Base exception for the application."""
    pass


class ConfigurationError(ApplicationError):
    """Raised when configuration is invalid."""
    pass


class LLMError(ApplicationError):
    """Raised when an LLM request fails."""
    pass


class ToolExecutionError(ApplicationError):
    """Raised when a tool execution fails."""
    pass


class GraphExecutionError(ApplicationError):
    """Raised when graph execution fails."""
    pass


class DepartmentExecutionError(ApplicationError):
    """Raised when a department execution fails."""
    pass


class ValidationError(ApplicationError):
    """Raised when input validation fails."""
    pass