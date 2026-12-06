"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_patient_types.py
Purpose: Patient type validation and type-specific rules.
Note: Synthetic data only, no real PHI.
"""
import pytest


PATIENT_TYPES = {"INPATIENT", "OUTPATIENT", "EMERGENCY", "OBSERVATION", "TELEHEALTH", "NEWBORN"}


def validate_patient_type(patient_type, location=None):
    if patient_type not in PATIENT_TYPES:
        return "Invalid patient type"
    if patient_type == "INPATIENT" and not location:
        return "Inpatient requires bed/location"
    if patient_type == "TELEHEALTH" and location:
        return "Telehealth should not have physical location"
    return "OK"


@pytest.mark.parametrize("patient_type", sorted(PATIENT_TYPES))
def test_valid_patient_types(patient_type):
    location = "MED-101" if patient_type == "INPATIENT" else None
    assert validate_patient_type(patient_type, location) == "OK"


def test_invalid_patient_type():
    assert validate_patient_type("UNKNOWN") == "Invalid patient type"


def test_inpatient_requires_location():
    assert validate_patient_type("INPATIENT") == "Inpatient requires bed/location"


def test_telehealth_no_physical_location():
    assert validate_patient_type("TELEHEALTH", "MED-101") == "Telehealth should not have physical location"
