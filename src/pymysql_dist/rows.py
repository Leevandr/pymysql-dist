from __future__ import annotations

from collections.abc import Iterable, Mapping
from datetime import date, datetime
from decimal import Decimal
from typing import Any


def first_or_none(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any] | None:
    for row in rows:
        return dict(row)
    return None


def rows_to_dicts(rows: Iterable[Mapping[str, Any]], *, normalize: bool = False) -> list[dict[str, Any]]:
    result = [dict(row) for row in rows]
    if not normalize:
        return result
    return [{key: normalize_value(value) for key, value in row.items()} for row in result]


def normalize_value(value: Any) -> Any:
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    return value

