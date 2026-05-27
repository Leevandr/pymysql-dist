from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class DatabaseConfig:
    host: str = "localhost"
    user: str = "root"
    password: str = ""
    database: str | None = None
    port: int = 3306
    charset: str = "utf8mb4"
    autocommit: bool = False

    @classmethod
    def from_env(cls, prefix: str = "MYSQL_") -> "DatabaseConfig":
        return cls(
            host=os.getenv(f"{prefix}HOST", "localhost"),
            user=os.getenv(f"{prefix}USER", "root"),
            password=os.getenv(f"{prefix}PASSWORD", ""),
            database=os.getenv(f"{prefix}DATABASE") or None,
            port=int(os.getenv(f"{prefix}PORT", "3306")),
            charset=os.getenv(f"{prefix}CHARSET", "utf8mb4"),
            autocommit=_env_bool(os.getenv(f"{prefix}AUTOCOMMIT"), False),
        )

    def as_connect_kwargs(self) -> dict[str, Any]:
        kwargs: dict[str, Any] = {
            "host": self.host,
            "user": self.user,
            "password": self.password,
            "port": self.port,
            "charset": self.charset,
            "autocommit": self.autocommit,
        }
        if self.database:
            kwargs["database"] = self.database
        return kwargs


def _env_bool(value: str | None, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}

