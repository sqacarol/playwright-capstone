"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_login_negative.py
Purpose: Negative login scenarios: wrong username, wrong password, both wrong.
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize(
    "username,password",
    [
        ("wrong_user", "secret_sauce"),          # wrong username
        ("standard_user", "wrong_password"),     # wrong password
        ("wrong_user", "wrong_password"),        # wrong username + wrong password
    ],
)
def test_login_rejected(page, username, password):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", username)
    page.fill("#password", password)
    page.click("#login-button")

    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_contain_text("Epic sadface")
    expect(page).to_have_url("https://www.saucedemo.com/")
