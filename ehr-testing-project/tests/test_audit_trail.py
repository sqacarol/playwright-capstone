"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_audit_trail.py
Purpose: Audit trail for record view, edit, export, and denied access.
Note: Synthetic data only, no real PHI.
"""
import pytest


class AuditTrail:
    def __init__(self):
        self.entries = []

    def log(self, user, action, patient_id, result="SUCCESS"):
        self.entries.append(
            {"user": user, "action": action, "patient": patient_id, "result": result}
        )


@pytest.fixture
def audit():
    return AuditTrail()


@pytest.mark.parametrize("action", ["VIEW", "EDIT", "EXPORT", "PRINT"])
def test_each_action_is_audited(audit, action):
    audit.log("dr.smith", action, "pat-001")
    assert audit.entries[-1]["action"] == action


def test_denied_access_is_audited(audit):
    audit.log("guest", "VIEW", "pat-001", result="DENIED")
    assert audit.entries[-1]["result"] == "DENIED"


def test_audit_entry_has_who_what_whom(audit):
    audit.log("nurse.lee", "VIEW", "pat-002")
    entry = audit.entries[-1]
    assert entry["user"] and entry["action"] and entry["patient"]


def test_audit_trail_is_append_only(audit):
    audit.log("dr.smith", "VIEW", "pat-001")
    audit.log("dr.smith", "EDIT", "pat-001")
    assert [e["action"] for e in audit.entries] == ["VIEW", "EDIT"]
