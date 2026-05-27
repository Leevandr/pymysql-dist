from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


class DictTableAdapter:
    def __init__(self, rows: Sequence[Mapping[str, Any]], headers: Sequence[str] | None = None) -> None:
        self.rows = [dict(row) for row in rows]
        self.headers = list(headers or self._detect_headers())

    def _detect_headers(self) -> list[str]:
        if not self.rows:
            return []
        return list(self.rows[0].keys())

    def row_count(self) -> int:
        return len(self.rows)

    def column_count(self) -> int:
        return len(self.headers)

    def value(self, row: int, column: int) -> Any:
        return self.rows[row].get(self.headers[column])

    def as_matrix(self) -> list[list[Any]]:
        return [[row.get(header) for header in self.headers] for row in self.rows]

