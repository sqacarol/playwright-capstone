"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_session_timeout.py
Purpose: Session timeout and cart persistence behavior.
"""

import re
from playwright.sync_api import expect


def login(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))


def test_session_timeout_redirects_to_login(page):
    login(page)
    page.context.clear_cookies()  # simulate session timeout
    page.goto("https://www.saucedemo.com/inventory.html")
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator("#login-button")).to_be_visible()


def test_cart_survives_relogin(page):
    login(page)
    item = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    item.get_by_role("button", name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    page.context.clear_cookies()  # session expires
    login(page)
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_cart_cleared_when_storage_cleared(page):
    login(page)
    item = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    item.get_by_role("button", name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    page.evaluate("localStorage.clear()")
    page.reload()
    expect(page.locator(".shopping_cart_badge")).to_have_count(0)
