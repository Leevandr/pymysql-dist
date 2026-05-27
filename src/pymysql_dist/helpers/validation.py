from __future__ import annotations

from decimal import Decimal
from typing import Any


def require_fields(data: dict[str, Any], fields: list[str]) -> None:
    missing = [field for field in fields if data.get(field) in (None, "")]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")


def to_int(value: object, default: int = 0) -> int:
    if value in (None, ""):
        return default
    return int(value)


def to_decimal(value: object, default: str = "0") -> Decimal:
    if value in (None, ""):
        return Decimal(default)
    return Decimal(str(value).replace(",", "."))

