"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_fhir_privacy_access.py
Purpose: FHIR resource shape, role access, and audit logging.
Note: Synthetic data only, no real PHI.
"""
import pytest


PATIENT = {"resourceType": "Patient", "id": "pat-001",
           "name": [{"family": "Doe", "given": ["Jane"]}], "birthDate": "1980-01-15"}


def test_fhir_patient_resource():
    assert PATIENT["resourceType"] == "Patient"
    assert PATIENT["name"][0]["family"] == "Doe"
    assert PATIENT["birthDate"] == "1980-01-15"


@pytest.mark.parametrize("role,allowed", [("physician", True), ("nurse", True), ("billing", False), ("guest", False)])
def test_role_based_record_access(role, allowed):
    assert (role in {"physician", "nurse"}) == allowed


def test_audit_log_on_record_view():
    audit = []
    audit.append({"user": "dr.smith", "action": "VIEW", "patient": "pat-001"})
    assert audit[0]["action"] == "VIEW"
