from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from pymysql.connections import Connection

from pymysql_dist.crud import TableGateway


class BaseRepository:
    table: str
    primary_key = "id"

    def __init__(self, connection: Connection) -> None:
        self.gateway = TableGateway(connection, self.table, self.primary_key)

    def list(self, columns: Sequence[str] | None = None) -> list[dict[str, Any]]:
        return self.gateway.all(columns=columns)

    def get(self, value: Any) -> dict[str, Any] | None:
        return self.gateway.find(value)

    def create(self, data: Mapping[str, Any]) -> int:
        return self.gateway.insert(data)

    def save(self, value: Any, data: Mapping[str, Any]) -> int:
        return self.gateway.update(value, data)

    def remove(self, value: Any) -> int:
        return self.gateway.delete(value)

