"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_pharmacy_clearinghouse.py
Purpose: Pharmacy eligibility, claim, rejection, and formulary checks.
Note: Synthetic data only, no real PHI.
"""
import pytest


MEMBER = {"member_id": "MBR10001", "plan": "PLAN-A", "active": True}
FORMULARY = {"NDC00001": {"tier": 1, "prior_auth": False},
             "NDC00002": {"tier": 3, "prior_auth": True}}


def check_eligibility(member):
    return "ACTIVE" if member["active"] else "INACTIVE"


def submit_claim(member, ndc, quantity):
    if not member["active"]:
        return {"status": "REJECTED", "reason": "Member not eligible"}
    if ndc not in FORMULARY:
        return {"status": "REJECTED", "reason": "Drug not on formulary"}
    if FORMULARY[ndc]["prior_auth"]:
        return {"status": "REJECTED", "reason": "Prior authorization required"}
    if quantity <= 0:
        return {"status": "REJECTED", "reason": "Invalid quantity"}
    return {"status": "PAID", "tier": FORMULARY[ndc]["tier"]}


def test_eligibility_active():
    assert check_eligibility(MEMBER) == "ACTIVE"


def test_claim_paid_for_formulary_drug():
    result = submit_claim(MEMBER, "NDC00001", 30)
    assert result == {"status": "PAID", "tier": 1}


def test_claim_rejected_prior_auth():
    result = submit_claim(MEMBER, "NDC00002", 30)
    assert result["status"] == "REJECTED"
    assert "Prior authorization" in result["reason"]


def test_claim_rejected_unknown_drug():
    assert submit_claim(MEMBER, "NDC99999", 30)["status"] == "REJECTED"


def test_claim_rejected_inactive_member():
    inactive = {**MEMBER, "active": False}
    assert submit_claim(inactive, "NDC00001", 30)["reason"] == "Member not eligible"


@pytest.mark.parametrize("qty", [0, -1])
def test_claim_rejected_invalid_quantity(qty):
    assert submit_claim(MEMBER, "NDC00001", qty)["status"] == "REJECTED"
