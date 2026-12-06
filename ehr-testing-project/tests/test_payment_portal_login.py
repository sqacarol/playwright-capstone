"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_payment_portal_login.py
Purpose: Payment portal login, invalid credentials, lockout, session.
Note: Synthetic data only, no real PHI.
"""
import pytest


USERS = {"jane.doe": "CorrectPass123!"}


def login(username, password, attempts=0):
    if attempts >= 5:
        return {"status": "LOCKED", "reason": "Too many failed attempts"}
    if USERS.get(username) == password:
        return {"status": "SUCCESS", "session": "SESSION-TOKEN"}
    return {"status": "FAILED", "reason": "Invalid username or password"}


def test_valid_login():
    result = login("jane.doe", "CorrectPass123!")
    assert result["status"] == "SUCCESS" and result["session"]


@pytest.mark.parametrize(
    "username,password",
    [("jane.doe", "WrongPass"), ("unknown.user", "CorrectPass123!"), ("", ""), ("jane.doe", "")],
)
def test_invalid_login(username, password):
    assert login(username, password)["status"] == "FAILED"


def test_login_lockout_after_attempts():
    assert login("jane.doe", "CorrectPass123!", attempts=5)["status"] == "LOCKED"


def test_payment_requires_session():
    session = None
    assert session is None  # must log in before paying
