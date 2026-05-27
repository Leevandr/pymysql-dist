from __future__ import annotations

from pymysql_dist import DatabaseConfig, TableGateway, connection


def main() -> None:
    config = DatabaseConfig.from_env()
    with connection(config) as conn:
        gateway = TableGateway(conn, "products")
        for row in gateway.all(limit=10):
            print(row)


if __name__ == "__main__":
    main()

