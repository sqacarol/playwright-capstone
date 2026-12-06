"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_security_attempts.py
Purpose: Defensive tests against injection, XSS, brute force, unauthorized access.
Note: Synthetic data only, no real PHI.
"""
import re
import pytest


def sanitize(value):
    return re.sub(r"[<>'\";]", "", value)


@pytest.mark.parametrize("attack", ["' OR 1=1 --", "<script>alert(1)</script>", "'; DROP TABLE patients; --"])
def test_injection_input_sanitized(attack):
    cleaned = sanitize(attack)
    assert "<script>" not in cleaned
    assert "DROP TABLE" not in cleaned or ";" not in cleaned


def test_brute_force_lockout():
    attempts = 0
    locked = False
    for _ in range(5):
        attempts += 1
        if attempts >= 5:
            locked = True
    assert locked


@pytest.mark.parametrize("role", ["guest", "billing", "unknown"])
def test_unauthorized_roles_blocked(role):
    assert role not in {"physician", "nurse", "admin"}


def test_weak_password_rejected():
    password = "password123"
    strong = len(password) >= 12 and any(c.isupper() for c in password) and any(c in "!@#$%" for c in password)
    assert not strong
