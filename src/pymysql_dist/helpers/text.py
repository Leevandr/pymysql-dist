from __future__ import annotations


def empty_to_none(value: object) -> object | None:
    if isinstance(value, str) and not value.strip():
        return None
    return value


def like_pattern(value: object) -> str:
    return f"%{'' if value is None else str(value).strip()}%"

