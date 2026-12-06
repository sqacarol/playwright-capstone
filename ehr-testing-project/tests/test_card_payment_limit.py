"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_card_payment_limit.py
Purpose: Card transaction and daily payment limit enforcement.
Note: Synthetic data only, no real card data.
"""
import pytest


TRANSACTION_LIMIT = 1000.00
DAILY_LIMIT = 2500.00


def pay_by_card(amount, paid_today=0.00):
    if amount > TRANSACTION_LIMIT:
        return {"status": "DECLINED", "reason": "Exceeds transaction limit"}
    if paid_today + amount > DAILY_LIMIT:
        return {"status": "DECLINED", "reason": "Exceeds daily limit"}
    return {"status": "APPROVED", "amount": amount}


def test_payment_at_limit_approved():
    assert pay_by_card(1000.00)["status"] == "APPROVED"


def test_payment_over_transaction_limit_declined():
    result = pay_by_card(1000.01)
    assert result["status"] == "DECLINED"
    assert "transaction limit" in result["reason"]


def test_payment_over_daily_limit_declined():
    result = pay_by_card(600.00, paid_today=2000.00)
    assert result["status"] == "DECLINED"
    assert "daily limit" in result["reason"]


@pytest.mark.parametrize("amount", [1500.00, 5000.00])
def test_large_payments_declined(amount):
    assert pay_by_card(amount)["status"] == "DECLINED"
