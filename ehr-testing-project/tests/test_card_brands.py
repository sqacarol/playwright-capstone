"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_card_brands.py
Purpose: Credit card brand detection and Luhn validation.
Note: Synthetic test card numbers only.
"""
import pytest


def card_brand(number):
    if number.startswith("4"):
        return "VISA"
    if number[:2] in {"51", "52", "53", "54", "55"} or 2221 <= int(number[:4]) <= 2720:
        return "MASTERCARD"
    if number[:2] in {"34", "37"}:
        return "AMEX"
    if number.startswith("6011") or number.startswith("65"):
        return "DISCOVER"
    return "UNKNOWN"


def luhn_valid(number):
    digits = [int(d) for d in number]
    checksum = 0
    for i, digit in enumerate(reversed(digits)):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        checksum += digit
    return checksum % 10 == 0


@pytest.mark.parametrize(
    "number,brand",
    [
        ("4111111111111111", "VISA"),
        ("5500005555555559", "MASTERCARD"),
        ("378282246310005", "AMEX"),
        ("6011111111111117", "DISCOVER"),
        ("1234567890123456", "UNKNOWN"),
    ],
)
def test_card_brand_detection(number, brand):
    assert card_brand(number) == brand


@pytest.mark.parametrize("number", ["4111111111111111", "5500005555555559", "378282246310005"])
def test_luhn_valid_test_cards(number):
    assert luhn_valid(number)


def test_luhn_invalid_card():
    assert not luhn_valid("4111111111111112")
