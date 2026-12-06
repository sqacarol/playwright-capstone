"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_shopping_scenarios.py
Purpose: Shopping cart and checkout calculation scenarios.
"""

import re
from playwright.sync_api import expect


def login(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))


def add_item(page, name):
    item = page.locator(".inventory_item").filter(has_text=name)
    item.get_by_role("button", name="Add to cart").click()


def remove_item(page, name):
    item = page.locator(".cart_item").filter(has_text=name)
    item.get_by_role("button", name="Remove").click()


def money(text):
    return float(re.search(r"\$([\d.]+)", text).group(1))


def check_calculations(page):
    page.click("#checkout")
    page.fill("#first-name", "Carol")
    page.fill("#last-name", "Deng")
    page.fill("#postal-code", "97229")
    page.click("#continue")

    page.wait_for_selector(".inventory_item_price")
    prices = [money(x) for x in page.locator(".inventory_item_price").all_inner_texts()]
    item_total = money(page.locator(".summary_subtotal_label").inner_text())
    tax = money(page.locator(".summary_tax_label").inner_text())
    total = money(page.locator(".summary_total_label").inner_text())

    assert item_total == round(sum(prices), 2)
    assert tax == round(item_total * 0.08, 2)
    assert total == round(item_total + tax, 2)


def test_shopping_add_remove_checkout_complete(page):
    login(page)
    add_item(page, "Sauce Labs Backpack")
    add_item(page, "Sauce Labs Bike Light")
    add_item(page, "Sauce Labs Bolt T-Shirt")
    expect(page.locator(".shopping_cart_badge")).to_have_text("3")

    page.click(".shopping_cart_link")
    check_calculations(page)
    page.click("#cancel")  # back to inventory = continue shopping

    page.click(".shopping_cart_link")
    remove_item(page, "Sauce Labs Bike Light")
    check_calculations(page)
    page.click("#cancel")

    add_item(page, "Sauce Labs Fleece Jacket")
    page.click(".shopping_cart_link")
    check_calculations(page)
    page.click("#finish")
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")


def test_shopping_checkout_cancel(page):
    login(page)
    add_item(page, "Sauce Labs Backpack")
    add_item(page, "Sauce Labs Onesie")
    page.click(".shopping_cart_link")
    page.click("#checkout")
    page.click("#cancel")
    expect(page).to_have_url(re.compile(r".*/cart\.html"))
    expect(page.locator(".cart_item")).to_have_count(2)


def test_shopping_remove_all_then_checkout(page):
    login(page)
    add_item(page, "Sauce Labs Backpack")
    add_item(page, "Sauce Labs Bike Light")
    page.click(".shopping_cart_link")
    check_calculations(page)
    page.click("#cancel")

    page.click(".shopping_cart_link")
    remove_item(page, "Sauce Labs Backpack")
    remove_item(page, "Sauce Labs Bike Light")
    expect(page.locator(".cart_item")).to_have_count(0)

    page.click("#checkout")
    page.fill("#first-name", "Carol")
    page.fill("#last-name", "Deng")
    page.fill("#postal-code", "97229")
    page.click("#continue")
    expect(page.locator(".summary_total_label")).to_contain_text("$0.00")
