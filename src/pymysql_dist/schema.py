from __future__ import annotations

from pathlib import Path

from pymysql.connections import Connection


def load_sql(path: str | Path, encoding: str = "utf-8") -> str:
    return Path(path).read_text(encoding=encoding)


def split_sql(script: str) -> list[str]:
    statements: list[str] = []
    current: list[str] = []

    for line in script.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("--"):
            continue
        current.append(line)
        if stripped.endswith(";"):
            statement = "\n".join(current).strip().rstrip(";").strip()
            if statement:
                statements.append(statement)
            current = []

    tail = "\n".join(current).strip()
    if tail:
        statements.append(tail)
    return statements


def execute_script(connection: Connection, script: str, *, commit: bool = True) -> int:
    statements = split_sql(script)
    with connection.cursor() as cursor:
        for statement in statements:
            cursor.execute(statement)
    if commit:
        connection.commit()
    return len(statements)

