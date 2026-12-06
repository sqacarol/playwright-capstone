import pytest
from playwright.sync_api import Playwright

BASE = "https://www.saucedemo.com"

@pytest.fixture(scope="session")
def auth_state(browser):
    context = browser.new_context()
    page = context.new_page()
    page.goto(BASE + "/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")
    context.storage_state(path="auth.json")
    context.close()
    return "auth.json"

@pytest.fixture()
def auth_page(browser, auth_state):
    context = browser.new_context(storage_state=auth_state)
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="session")
def api(playwright: Playwright):
    ctx = playwright.request.new_context(base_url="https://jsonplaceholder.typicode.com")
    yield ctx
    ctx.dispose()
