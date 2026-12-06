"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_multiple_tabs.py
Purpose: Cart synchronization across multiple browser tabs.
"""

import re
from playwright.sync_api import expect


def login(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))


def test_cart_sync_across_tabs(context):
    page1 = context.new_page()
    login(page1)

    page2 = context.new_page()
    page2.goto("https://www.saucedemo.com/inventory.html")
    expect(page2.locator(".shopping_cart_badge")).to_have_count(0)

    item = page1.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    item.get_by_role("button", name="Add to cart").click()
    expect(page1.locator(".shopping_cart_badge")).to_have_text("1")

    page2.reload()
    expect(page2.locator(".shopping_cart_badge")).to_have_text("1")

    page2.click(".shopping_cart_link")
    page2.get_by_role("button", name="Remove").click()
    expect(page2.locator(".cart_item")).to_have_count(0)

    page1.reload()
    expect(page1.locator(".shopping_cart_badge")).to_have_count(0)
