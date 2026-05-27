from __future__ import annotations

import re

from pymysql_dist.errors import InvalidIdentifierError

IDENTIFIER_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def validate_identifier(identifier: str) -> str:
    if not IDENTIFIER_RE.fullmatch(identifier):
        raise InvalidIdentifierError(f"Unsafe SQL identifier: {identifier!r}")
    return identifier


def quote_identifier(identifier: str) -> str:
    return f"`{validate_identifier(identifier)}`"

