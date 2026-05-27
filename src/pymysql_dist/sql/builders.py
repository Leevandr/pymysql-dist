from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from pymysql_dist.errors import EmptyDataError

from .identifiers import quote_identifier


def select_sql(
    table: str,
    *,
    columns: Sequence[str] | None = None,
    where: str | None = None,
    order_by: str | None = None,
    limit: int | None = None,
    offset: int | None = None,
) -> str:
    selected = ", ".join(quote_identifier(column) for column in columns) if columns else "*"
    query = f"select {selected} from {quote_identifier(table)}"
    if where:
        query += f" where {where}"
    if order_by:
        query += f" order by {order_by}"
    if limit is not None:
        query += f" limit {int(limit)}"
    if offset is not None:
        query += f" offset {int(offset)}"
    return query


def insert_sql(table: str, data: Mapping[str, Any]) -> tuple[str, tuple[Any, ...]]:
    if not data:
        raise EmptyDataError("Insert data must not be empty.")
    columns = list(data)
    quoted_columns = ", ".join(quote_identifier(column) for column in columns)
    placeholders = ", ".join(["%s"] * len(columns))
    query = f"insert into {quote_identifier(table)} ({quoted_columns}) values ({placeholders})"
    return query, tuple(data[column] for column in columns)


def update_sql(table: str, data: Mapping[str, Any], where: str) -> tuple[str, tuple[Any, ...]]:
    if not data:
        raise EmptyDataError("Update data must not be empty.")
    columns = list(data)
    assignments = ", ".join(f"{quote_identifier(column)} = %s" for column in columns)
    query = f"update {quote_identifier(table)} set {assignments} where {where}"
    return query, tuple(data[column] for column in columns)


def delete_sql(table: str, where: str) -> str:
    return f"delete from {quote_identifier(table)} where {where}"

