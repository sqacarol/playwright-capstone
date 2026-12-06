"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_card_validation.py
Purpose: Expired card, CVV, expiry, amount, ZIP, and name validation.
Note: Synthetic test data only, no real card data.
"""
import re
import pytest
from datetime import date


def validate_card(name, exp, cvv, amount, zipcode, account_name="JANE DOE"):
    errors = []
    if name.strip().upper() != account_name:
        errors.append("Name does not match account")
    if not re.match(r"^(0[1-9]|1[0-2])/\d{2}$", exp):
        errors.append("Invalid expiration format")
    else:
        month, year = int(exp[:2]), 2000 + int(exp[3:])
        if (year, month) < (date.today().year, date.today().month):
            errors.append("Card expired")
    if not re.match(r"^\d{3,4}$", cvv):
        errors.append("Invalid CVV")
    if amount <= 0:
        errors.append("Invalid amount")
    if not re.match(r"^\d{5}(-\d{4})?$", zipcode):
        errors.append("Invalid ZIP code")
    return errors


def test_valid_card_passes():
    assert validate_card("Jane Doe", "12/30", "123", 50.00, "97229") == []


@pytest.mark.parametrize(
    "kwargs,expected",
    [
        ({"exp": "01/20"}, "Card expired"),
        ({"exp": "13/30"}, "Invalid expiration format"),
        ({"cvv": "12"}, "Invalid CVV"),
        ({"cvv": "abc"}, "Invalid CVV"),
        ({"amount": 0}, "Invalid amount"),
        ({"amount": -10}, "Invalid amount"),
        ({"zipcode": "9722"}, "Invalid ZIP code"),
        ({"zipcode": "ABCDE"}, "Invalid ZIP code"),
        ({"name": "John Smith"}, "Name does not match account"),
    ],
)
def test_invalid_card_fields(kwargs, expected):
    base = {"name": "Jane Doe", "exp": "12/30", "cvv": "123", "amount": 50.00, "zipcode": "97229"}
    base.update(kwargs)
    assert expected in validate_card(**base)
