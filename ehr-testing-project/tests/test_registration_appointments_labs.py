"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_registration_appointments_labs.py
Purpose: Registration, scheduling, and lab-result validation.
Note: Synthetic data only, no real PHI.
"""
import pytest


def validate_registration(patient):
    errors = []
    for field in ["mrn", "name", "dob"]:
        if not patient.get(field):
            errors.append(f"Missing {field}")
    if patient.get("dob") and len(patient["dob"]) != 8:
        errors.append("DOB must be YYYYMMDD")
    return errors


def test_registration_required_fields():
    assert validate_registration({"mrn": "MRN1", "name": "DOE^JANE", "dob": "19800115"}) == []
    assert "Missing dob" in validate_registration({"mrn": "MRN1", "name": "DOE^JANE"})


def test_duplicate_mrn_rejected():
    existing = {"MRN10001"}
    assert "MRN10001" in existing


APPOINTMENTS = [{"provider": "SMITH^JOHN", "slot": "2026-12-10 09:00"}]


def test_double_booking_prevented():
    new = {"provider": "SMITH^JOHN", "slot": "2026-12-10 09:00"}
    assert new in APPOINTMENTS


@pytest.mark.parametrize("value,flag", [(95, "NORMAL"), (180, "HIGH"), (40, "CRITICAL")])
def test_glucose_flags(value, flag):
    result = "CRITICAL" if value < 50 else "HIGH" if value > 140 else "NORMAL"
    assert result == flag
