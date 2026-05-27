from __future__ import annotations

from typing import Any

from .identifiers import quote_identifier


def equals_filter(column: str, value: Any) -> tuple[str, tuple[Any, ...]]:
    return f"{quote_identifier(column)} = %s", (value,)


def contains_filter(column: str, value: Any) -> tuple[str, tuple[Any, ...]]:
    return f"{quote_identifier(column)} like %s", (f"%{value}%",)


def where_clause(*parts: tuple[str, tuple[Any, ...]], glue: str = "and") -> tuple[str, tuple[Any, ...]]:
    expressions: list[str] = []
    params: list[Any] = []
    for expression, values in parts:
        if expression:
            expressions.append(f"({expression})")
            params.extend(values)
    if not expressions:
        return "", ()
    return f" {glue} ".join(expressions), tuple(params)

