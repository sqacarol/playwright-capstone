"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_debit_card.py
Purpose: Debit card funds, PIN, and daily limit checks.
Note: Synthetic data only, no real card data.
"""
import pytest


def debit_payment(amount, account_balance, pin_correct=True, spent_today=0.00):
    if not pin_correct:
        return {"status": "DECLINED", "reason": "Incorrect PIN"}
    if amount > account_balance:
        return {"status": "DECLINED", "reason": "Insufficient funds"}
    if spent_today + amount > 2000.00:
        return {"status": "DECLINED", "reason": "Daily debit limit exceeded"}
    return {"status": "APPROVED", "remaining": round(account_balance - amount, 2)}


def test_debit_approved():
    assert debit_payment(100.00, 500.00)["status"] == "APPROVED"


def test_debit_insufficient_funds():
    result = debit_payment(600.00, 500.00)
    assert result["reason"] == "Insufficient funds"


def test_debit_wrong_pin():
    assert debit_payment(100.00, 500.00, pin_correct=False)["reason"] == "Incorrect PIN"


def test_debit_daily_limit():
    result = debit_payment(500.00, 5000.00, spent_today=1600.00)
    assert result["reason"] == "Daily debit limit exceeded"
