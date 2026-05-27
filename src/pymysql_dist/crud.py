from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from pymysql.connections import Connection

from .sql.builders import delete_sql, insert_sql, select_sql, update_sql
from .sql.sorting import build_order_by


class TableGateway:
    def __init__(self, connection: Connection, table: str, primary_key: str = "id") -> None:
        self.connection = connection
        self.table = table
        self.primary_key = primary_key

    def all(
        self,
        *,
        columns: Sequence[str] | None = None,
        order_by: str | None = None,
        direction: str = "asc",
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[dict[str, Any]]:
        order_sql = build_order_by(order_by, columns, direction) if order_by else ""
        query = select_sql(self.table, columns=columns, order_by=order_sql, limit=limit, offset=offset)
        with self.connection.cursor() as cursor:
            cursor.execute(query)
            return list(cursor.fetchall())

    def find(self, value: Any, *, columns: Sequence[str] | None = None) -> dict[str, Any] | None:
        query = select_sql(self.table, columns=columns, where=f"`{self.primary_key}` = %s", limit=1)
        with self.connection.cursor() as cursor:
            cursor.execute(query, (value,))
            return cursor.fetchone()

    def insert(self, data: Mapping[str, Any], *, commit: bool = True) -> int:
        query, params = insert_sql(self.table, data)
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            new_id = int(cursor.lastrowid)
        if commit:
            self.connection.commit()
        return new_id

    def update(self, value: Any, data: Mapping[str, Any], *, commit: bool = True) -> int:
        query, params = update_sql(self.table, data, f"`{self.primary_key}` = %s")
        with self.connection.cursor() as cursor:
            count = cursor.execute(query, (*params, value))
        if commit:
            self.connection.commit()
        return int(count)

    def delete(self, value: Any, *, commit: bool = True) -> int:
        query = delete_sql(self.table, f"`{self.primary_key}` = %s")
        with self.connection.cursor() as cursor:
            count = cursor.execute(query, (value,))
        if commit:
            self.connection.commit()
        return int(count)

