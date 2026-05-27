import pytest

from pymysql_dist.sql import insert_sql, select_sql


def test_select_sql_quotes_identifiers():
    assert select_sql("products", columns=["id", "title"]) == "select `id`, `title` from `products`"


def test_insert_sql_builds_query_and_params():
    query, params = insert_sql("products", {"title": "Boots", "price": 10})

    assert query == "insert into `products` (`title`, `price`) values (%s, %s)"
    assert params == ("Boots", 10)


def test_invalid_identifier_is_rejected():
    with pytest.raises(ValueError):
        select_sql("products; drop table users")

