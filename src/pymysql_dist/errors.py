class PyMySQLDistError(Exception):
    """Base package error."""


class InvalidIdentifierError(PyMySQLDistError, ValueError):
    """Raised when an SQL identifier is unsafe."""


class EmptyDataError(PyMySQLDistError, ValueError):
    """Raised when insert or update data is empty."""

