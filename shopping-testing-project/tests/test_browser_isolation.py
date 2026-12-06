"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_browser_isolation.py
Purpose: Private/incognito context isolation.
"""

import re
from playwright.sync_api import expect


def login(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))


def test_private_context_is_isolated(browser):
    normal = browser.new_context()
    page = normal.new_page()
    login(page)
    item = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    item.get_by_role("button", name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    private = browser.new_context()  # like a private/incognito window
    private_page = private.new_page()
    private_page.goto("https://www.saucedemo.com/inventory.html")
    expect(private_page).to_have_url("https://www.saucedemo.com/")
    expect(private_page.locator("#login-button")).to_be_visible()

    normal.close()
    private.close()
