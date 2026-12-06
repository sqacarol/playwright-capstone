"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_mobile_devices.py
Purpose: Mobile device emulation: iPhone, iPad, Pixel, Galaxy.
"""

import re
import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize(
    "device_name",
    ["iPhone 15", "iPad Pro 11", "Pixel 7", "Galaxy S24"],
)
def test_login_on_mobile_devices(playwright, browser, device_name):
    context = browser.new_context(**playwright.devices[device_name])
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.tap("#login-button")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.locator(".inventory_item")).to_have_count(6)
    context.close()
