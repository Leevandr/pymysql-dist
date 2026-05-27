"""Small support helpers for PyMySQL-based applications."""

from .config import DatabaseConfig
from .connection import connect, connection
from .crud import TableGateway
from .pagination import Page, Pagination
from .rows import first_or_none, rows_to_dicts

__all__ = [
    "DatabaseConfig",
    "Page",
    "Pagination",
    "TableGateway",
    "connect",
    "connection",
    "first_or_none",
    "rows_to_dicts",
]

__version__ = "0.1.0"

