"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_identical_name_patients.py
Purpose: Patients with identical names distinguished by MRN and DOB.
Note: Synthetic data only, no real PHI.
"""
import pytest


PATIENTS = [
    {"mrn": "MRN10001", "name": "DOE^JANE", "dob": "19800115"},
    {"mrn": "MRN10002", "name": "DOE^JANE", "dob": "19920322"},
    {"mrn": "MRN10003", "name": "DOE^JANE", "dob": "19800115"},
]


def find_by_name(name):
    return [p for p in PATIENTS if p["name"] == name]


def find_by_mrn(mrn):
    matches = [p for p in PATIENTS if p["mrn"] == mrn]
    assert len(matches) == 1, "MRN must identify exactly one patient"
    return matches[0]


def possible_duplicates():
    seen = {}
    dupes = []
    for p in PATIENTS:
        key = (p["name"], p["dob"])
        if key in seen:
            dupes.append((seen[key], p))
        seen[key] = p
    return dupes


def test_identical_name_returns_multiple_patients():
    assert len(find_by_name("DOE^JANE")) == 3


def test_mrn_selects_exact_patient():
    patient = find_by_mrn("MRN10002")
    assert patient["dob"] == "19920322"


def test_same_name_different_dob_not_duplicate():
    dupes = possible_duplicates()
    assert all(a["dob"] == b["dob"] for a, b in dupes)


def test_same_name_same_dob_flagged_as_possible_duplicate():
    dupes = possible_duplicates()
    assert len(dupes) == 1
    assert dupes[0][0]["mrn"] == "MRN10001"
    assert dupes[0][1]["mrn"] == "MRN10003"
