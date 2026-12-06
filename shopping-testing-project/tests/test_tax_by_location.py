"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_tax_by_location.py
Purpose: Sales tax calculations by state and city.
"""

import pytest
from decimal import Decimal, ROUND_HALF_UP


# Combined state + local sales tax rates (examples for testing)
TAX_RATES = {
    ("OR", "Portland"): 0.0000,
    ("CA", "San Francisco"): 0.08625,
    ("WA", "Seattle"): 0.1025,
    ("TX", "Austin"): 0.0825,
    ("NY", "New York City"): 0.08875,
}


def checkout_total(item_total, state, city):
    rate = TAX_RATES[(state, city)]
    tax = float(Decimal(str(item_total * rate)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    return tax, round(item_total + tax, 2)


@pytest.mark.parametrize(
    "state,city,item_total,expected_tax,expected_total",
    [
        ("OR", "Portland", 100.00, 0.00, 100.00),
        ("CA", "San Francisco", 100.00, 8.63, 108.63),
        ("WA", "Seattle", 100.00, 10.25, 110.25),
        ("TX", "Austin", 100.00, 8.25, 108.25),
        ("NY", "New York City", 100.00, 8.88, 108.88),
    ],
)
def test_sales_tax_by_state_city(state, city, item_total, expected_tax, expected_total):
    tax, total = checkout_total(item_total, state, city)
    assert tax == expected_tax
    assert total == expected_total


def test_unknown_location_raises():
    with pytest.raises(KeyError):
        checkout_total(100.00, "ZZ", "Nowhere")
