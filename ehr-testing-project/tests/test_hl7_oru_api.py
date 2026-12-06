"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_hl7_oru_api.py
Purpose: HL7 ORU lab-result parsing and mock EHR API response checks.
Note: Synthetic data only, no real PHI.
"""
import pytest


SAMPLE_ORU = (
    "MSH|^~\\&|LAB|HOSPITAL|EHR|HOSPITAL|20261205170000||ORU^R01|MSG00002|P|2.5\r"
    "PID|1||MRN12345^^^HOSPITAL^MR||DOE^JANE||19800115|F\r"
    "OBR|1||LAB001|GLU^Glucose\r"
    "OBX|1|NM|GLU^Glucose||180|mg/dL|70-140|H|||F"
)


def parse_hl7(message):
    return {line.split("|")[0]: line.split("|") for line in message.split("\r")}


def test_oru_message_type():
    assert parse_hl7(SAMPLE_ORU)["MSH"][8] == "ORU^R01"


def test_oru_glucose_value_and_flag():
    obx = parse_hl7(SAMPLE_ORU)["OBX"]
    assert obx[5] == "180"
    assert obx[8] == "H"


def mock_api_get_patient(patient_id):
    if patient_id == "pat-001":
        return 200, {"resourceType": "Patient", "id": "pat-001"}
    return 404, {"error": "Patient not found"}


def test_mock_api_patient_found():
    status, body = mock_api_get_patient("pat-001")
    assert status == 200 and body["id"] == "pat-001"


def test_mock_api_patient_not_found():
    status, body = mock_api_get_patient("pat-999")
    assert status == 404 and "not found" in body["error"]
