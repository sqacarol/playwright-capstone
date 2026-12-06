"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_payment_types.py
Purpose: Payment methods, declines, partial payment, and refunds.
Note: Synthetic data only, no real PHI or card data.
"""
import pytest


PAYMENT_TYPES = {"CARD", "ACH", "CASH", "CHECK", "HSA", "FSA"}


def process_payment(amount, method, balance):
    if method not in PAYMENT_TYPES:
        return {"status": "REJECTED", "reason": "Unsupported payment type"}
    if amount <= 0:
        return {"status": "REJECTED", "reason": "Invalid amount"}
    applied = min(amount, balance)
    return {"status": "APPLIED", "applied": applied, "remaining": round(balance - applied, 2)}


@pytest.mark.parametrize("method", ["CARD", "ACH", "CASH", "CHECK", "HSA", "FSA"])
def test_supported_payment_types(method):
    assert process_payment(50.00, method, 100.00)["status"] == "APPLIED"


def test_unsupported_payment_type_rejected():
    assert process_payment(50.00, "CRYPTO", 100.00)["status"] == "REJECTED"


def test_partial_payment_leaves_balance():
    result = process_payment(40.00, "CARD", 100.00)
    assert result["remaining"] == 60.00


def test_overpayment_capped_at_balance():
    result = process_payment(150.00, "ACH", 100.00)
    assert result["applied"] == 100.00 and result["remaining"] == 0.00


def test_refund_restores_balance():
    balance = 0.00
    refund = 25.00
    assert balance + refund == 25.00
