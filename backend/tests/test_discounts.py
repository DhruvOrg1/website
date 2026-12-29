"""Unit tests for the discount helpers."""

from types import SimpleNamespace

import pytest

from app.discounts import discounted_price


@pytest.mark.parametrize(
    "price, percent, expected",
    [(100, 0, 100), (100, 25, 75), (80, 50, 40)],
)
def test_discounted_price(price, percent, expected):
    product = SimpleNamespace(price=price)
    assert discounted_price(product, percent) == expected


def test_full_discount_is_free():
    assert discounted_price(SimpleNamespace(price=50), 100) == 0


def test_price_is_not_changed_on_the_product():
    product = SimpleNamespace(price=10)
    discounted_price(product, 10)
    assert product.price == 10
