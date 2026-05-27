from __future__ import annotations

from collections.abc import Sequence

from .identifiers import quote_identifier


def build_order_by(column: str | None, allowed: Sequence[str] | None = None, direction: str = "asc") -> str:
    if not column:
        return ""
    if allowed is not None and column not in allowed:
        raise ValueError(f"Sorting by {column!r} is not allowed.")

    normalized_direction = direction.lower().strip()
    if normalized_direction not in {"asc", "desc"}:
        normalized_direction = "asc"
    return f"{quote_identifier(column)} {normalized_direction}"

