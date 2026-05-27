from datetime import date
from decimal import Decimal

from pymysql_dist.rows import normalize_value


def test_normalize_decimal_and_date():
    assert normalize_value(Decimal("10.50")) == 10.5
    assert normalize_value(date(2026, 5, 27)) == "2026-05-27"

