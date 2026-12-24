import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from price import final_price  # noqa: E402


@pytest.mark.parametrize(
    "price, discount, expected",
    [
        (100, 20, 80.0),
        (80.0, 25.0, 60.0),
        (19.99, 15, 16.99),  # rounded to 2 decimals
        (10, 33.333, 6.67),  # fractional discount
        (50, 0, 50.0),  # lower discount bound
        (50, 100, 0.0),  # upper discount bound
        (0, 50, 0.0),  # zero price
    ],
)
def test_returns_discounted_price(price, discount, expected):
    assert final_price(price, discount) == expected


@pytest.mark.parametrize("price", [-0.01, -100])
def test_negative_price_raises(price):
    with pytest.raises(ValueError):
        final_price(price, 10)


@pytest.mark.parametrize("discount", [-0.01, -50, 100.01, 200])
def test_discount_out_of_range_raises(discount):
    with pytest.raises(ValueError):
        final_price(100, discount)
