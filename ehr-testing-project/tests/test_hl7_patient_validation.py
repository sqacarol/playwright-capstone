"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_hl7_patient_validation.py
Purpose: HL7 ADT message parsing and patient validation with synthetic data.
Note: No real PHI. All patient data is fabricated for testing.
"""
import pytest


SAMPLE_ADT = (
    "MSH|^~\\&|EHR|HOSPITAL|LAB|HOSPITAL|20261205160000||ADT^A01|MSG00001|P|2.5\r"
    "PID|1||MRN12345^^^HOSPITAL^MR||DOE^JANE||19800115|F|||123 Main St^^Portland^OR^97229\r"
    "PV1|1|I|MED^101^1||||123456^SMITH^JOHN"
)


def parse_hl7(message):
    segments = {}
    for line in message.split("\r"):
        fields = line.split("|")
        segments[fields[0]] = fields
    return segments


def test_hl7_message_type_is_adt_a01():
    seg = parse_hl7(SAMPLE_ADT)
    assert seg["MSH"][8] == "ADT^A01"


def test_patient_has_mrn_name_dob():
    seg = parse_hl7(SAMPLE_ADT)
    pid = seg["PID"]
    assert "MRN12345" in pid[3]
    assert pid[5] == "DOE^JANE"
    assert pid[7] == "19800115"


def test_patient_dob_format_yyyymmdd():
    seg = parse_hl7(SAMPLE_ADT)
    dob = seg["PID"][7]
    assert len(dob) == 8 and dob.isdigit()


@pytest.mark.parametrize("missing", ["PID", "PV1"])
def test_required_segments_present(missing):
    seg = parse_hl7(SAMPLE_ADT)
    assert missing in seg


def test_no_real_phi_marker():
    assert "DOE^JANE" in SAMPLE_ADT  # synthetic test patient only
