"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_icd_provider_practice.py
Purpose: ICD-10 code validation, provider NPI, and practice checks.
Note: Synthetic data only, no real PHI.
"""
import re
import pytest


ICD10_PATTERN = re.compile(r"^[A-TV-Z][0-9][0-9AB](\.[0-9A-TV-Z]{1,4})?$")

DIAGNOSES = {
    "E11.9": "Type 2 diabetes mellitus without complications",
    "I10": "Essential hypertension",
    "J06.9": "Acute upper respiratory infection",
}

PROVIDERS = [
    {"name": "SMITH^JOHN", "npi": "1234567893", "practice": "Portland Family Medicine", "specialty": "Family Medicine"},
    {"name": "LEE^MARY", "npi": "9876543213", "practice": "Portland Family Medicine", "specialty": "Pediatrics"},
]


@pytest.mark.parametrize("code", ["E11.9", "I10", "J06.9", "M54.50"])
def test_valid_icd10_format(code):
    assert ICD10_PATTERN.match(code)


@pytest.mark.parametrize("code", ["", "123", "E1", "XYZ.1", "E11.99999"])
def test_invalid_icd10_format(code):
    assert not ICD10_PATTERN.match(code)


def test_diagnosis_lookup():
    assert "diabetes" in DIAGNOSES["E11.9"].lower()


def test_provider_npi_is_10_digits():
    for provider in PROVIDERS:
        assert len(provider["npi"]) == 10 and provider["npi"].isdigit()


def test_providers_belong_to_practice():
    assert all(p["practice"] == "Portland Family Medicine" for p in PROVIDERS)


def test_provider_specialties_distinct():
    specialties = {p["specialty"] for p in PROVIDERS}
    assert specialties == {"Family Medicine", "Pediatrics"}
