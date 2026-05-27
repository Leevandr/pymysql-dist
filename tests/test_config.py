from pymysql_dist import DatabaseConfig


def test_connect_kwargs_skip_empty_database():
    config = DatabaseConfig(database=None)

    kwargs = config.as_connect_kwargs()

    assert "database" not in kwargs
    assert kwargs["host"] == "localhost"

