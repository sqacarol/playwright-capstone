"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_late_fee.py
Purpose: Late-fee grace period, percentage, cap, and waiver rules.
Note: Synthetic data only, no real PHI.
"""
from decimal import Decimal, ROUND_HALF_UP
import pytest


GRACE_DAYS = 30
LATE_RATE = 0.015
LATE_CAP = 25.00


def money(value):
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def late_fee(balance, days_overdue, waived=False):
    if waived or balance <= 0 or days_overdue <= GRACE_DAYS:
        return 0.00
    return money(min(balance * LATE_RATE, LATE_CAP))


@pytest.mark.parametrize(
    "balance,days,expected",
    [
        (200.00, 15, 0.00),
        (200.00, 30, 0.00),
        (200.00, 31, 3.00),
        (5000.00, 60, 25.00),
        (0.00, 90, 0.00),
    ],
)
def test_late_fee_rules(balance, days, expected):
    assert late_fee(balance, days) == expected


def test_late_fee_waived():
    assert late_fee(500.00, 90, waived=True) == 0.00
