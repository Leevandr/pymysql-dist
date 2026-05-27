from __future__ import annotations

from dataclasses import dataclass
from math import ceil
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Pagination:
    page: int = 1
    per_page: int = 20

    @property
    def limit(self) -> int:
        return max(1, self.per_page)

    @property
    def offset(self) -> int:
        return max(0, self.page - 1) * self.limit


@dataclass(frozen=True, slots=True)
class Page(Generic[T]):
    items: list[T]
    total: int
    pagination: Pagination

    @property
    def pages(self) -> int:
        return ceil(self.total / self.pagination.limit) if self.total else 0

    @property
    def has_next(self) -> bool:
        return self.pagination.page < self.pages

    @property
    def has_previous(self) -> bool:
        return self.pagination.page > 1

