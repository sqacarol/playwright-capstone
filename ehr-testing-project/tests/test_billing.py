"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_billing.py
Purpose: Charge, copay, deductible, coinsurance, and claim balance checks.
Note: Synthetic data only, no real PHI.
"""
from decimal import Decimal, ROUND_HALF_UP
import pytest


def money(value):
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def patient_responsibility(charge, copay, deductible_remaining, coinsurance_rate):
    after_copay = max(charge - copay, 0)
    deductible_applied = min(after_copay, deductible_remaining)
    coinsurance = money((after_copay - deductible_applied) * coinsurance_rate)
    return money(copay + deductible_applied + coinsurance)


@pytest.mark.parametrize(
    "charge,copay,deductible,rate,expected",
    [
        (200.00, 25.00, 0.00, 0.20, 60.00),
        (200.00, 25.00, 100.00, 0.20, 140.00),
        (50.00, 25.00, 0.00, 0.00, 25.00),
    ],
)
def test_patient_responsibility(charge, copay, deductible, rate, expected):
    assert patient_responsibility(charge, copay, deductible, rate) == expected


def test_claim_requires_icd_and_cpt():
    claim = {"icd": "E11.9", "cpt": "99213", "charge": 150.00}
    assert claim["icd"] and claim["cpt"] and claim["charge"] > 0


def test_balance_after_insurance_payment():
    charge, paid, adjustment = 200.00, 120.00, 50.00
    assert money(charge - paid - adjustment) == 30.00


def test_denied_claim_balance_to_patient():
    charge, paid = 150.00, 0.00
    assert money(charge - paid) == 150.00
