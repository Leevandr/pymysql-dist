from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

import pymysql
from pymysql.connections import Connection
from pymysql.cursors import DictCursor

from .config import DatabaseConfig


def connect(config: DatabaseConfig | None = None, **overrides: Any) -> Connection:
    config = config or DatabaseConfig.from_env()
    kwargs = config.as_connect_kwargs()
    kwargs.update(overrides)
    kwargs.setdefault("cursorclass", DictCursor)
    return pymysql.connect(**kwargs)


@contextmanager
def connection(config: DatabaseConfig | None = None, **overrides: Any) -> Iterator[Connection]:
    conn = connect(config, **overrides)
    try:
        yield conn
    finally:
        conn.close()

